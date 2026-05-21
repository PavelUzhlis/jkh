
from app.database.database import get_connection

def calculate_invoice(previous, current, tariff):
    if current < previous:
        raise ValueError(
            'Ошибка: Новые показания не могут быть меньше прошлых!'
        )

    consumption = current - previous
    return consumption * tariff

def calculate_by_normative(normative, residents, tariff):
    return normative * residents * tariff

def batch_calculation():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM apartments")
    apartments = cursor.fetchall()

    for apartment in apartments:
        apartment_id = apartment[0]

        cursor.execute(
            "SELECT * FROM meters WHERE apartment_id=?",
            (apartment_id,)
        )

        meters = cursor.fetchall()

        for meter in meters:
            previous = meter[3]
            current = meter[4]

            if current is None:
                total = calculate_by_normative(5, apartment[4], 50)
            else:
                total = calculate_invoice(previous, current, 50)

            cursor.execute('''
            INSERT INTO invoices(
                apartment_id,
                service_name,
                consumption,
                tariff,
                total,
                month
            ) VALUES(?,?,?,?,?,?)
            ''', (
                apartment_id,
                meter[2],
                current - previous if current else 5,
                50,
                total,
                'Май 2026'
            ))

    conn.commit()
    conn.close()
