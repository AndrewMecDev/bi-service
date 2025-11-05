from datetime import date
from sqlalchemy import text
from sqlalchemy.orm import Session
from decimal import Decimal

# Resúmenes

def fetch_summary(session: Session) -> dict:
    # Conteo users
    users_count = session.execute(text("SELECT COUNT(*) FROM users")).scalar_one()
    accounts_count = session.execute(text("SELECT COUNT(*) FROM accounts")).scalar_one()
    # Suma balances (NULL-safe)
    total_balance = session.execute(text("SELECT COALESCE(SUM(balance),0) FROM accounts")).scalar_one()
    # Transferencias (asumimos status COMPLETED para monto)
    transfers_count = session.execute(text("SELECT COUNT(*) FROM transfers")).scalar_one()
    transfers_amount = session.execute(text(
        """
        SELECT COALESCE(SUM(amount),0) FROM transfers
        WHERE status = 'COMPLETED'
        """
    )).scalar_one()

    def to_float(x):
        if isinstance(x, Decimal):
            return float(x)
        return float(x or 0)

    return {
        "users": int(users_count or 0),
        "accounts": int(accounts_count or 0),
        "total_balance": to_float(total_balance),
        "transfers": int(transfers_count or 0),
        "transfers_amount": to_float(transfers_amount),
    }

# Serie diaria de transferencias

def fetch_transfers_daily(session: Session, from_date: date, to_date: date):
    rows = session.execute(text(
        """
        SELECT DATE(created_at) as d,
               COUNT(*) as cnt,
               COALESCE(SUM(CASE WHEN status='COMPLETED' THEN amount ELSE 0 END),0) as amt
        FROM transfers
        WHERE DATE(created_at) BETWEEN :f AND :t
        GROUP BY DATE(created_at)
        ORDER BY d ASC
        """
    ), {"f": from_date, "t": to_date}).all()

    result = []
    for (d, cnt, amt) in rows:
        result.append({
            "date": d.strftime("%Y-%m-%d"),
            "count": int(cnt or 0),
            "amount": float(amt or 0),
        })
    return result

# Top usuarios por monto transferido (sumando como emisor)

def fetch_top_users(session: Session, limit: int):
    # Asumimos username está en users y transfer.from_account_id vincula a accounts.user_id
    rows = session.execute(text(
        """
        SELECT u.username as username,
               COALESCE(SUM(t.amount),0) as total
        FROM transfers t
        JOIN accounts a ON a.id = t.from_account_id
        JOIN users u ON u.id = a.user_id
        WHERE t.status = 'COMPLETED'
        GROUP BY u.username
        ORDER BY total DESC
        LIMIT :lim
        """
    ), {"lim": limit}).all()

    return [
        {"username": r.username, "total_transferred": float(r.total or 0)} for r in rows
    ]
