from database.DB_connect import DBConnect
from model.airport import Airport

class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_states(minflights):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select a.STATE as state
                    from airports a inner join flights f on(f.ORIGIN_AIRPORT_ID = a.id)
                    group by a.STATE
                    having count(*) >= %s
                    """
        cursor.execute(query, (minflights,))

        result = cursor.fetchall()

        cursor.close()
        conn.close()
        return [el['state'] for el in result]

    @staticmethod
    def get_all_connections():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select a1.STATE as start, a2.STATE as arrive, count(*) as totflights
                    from flights f, airports a1, airports a2
                    where f.ORIGIN_AIRPORT_ID = a1.ID and f.DESTINATION_AIRPORT_ID = a2.ID and a1.STATE <> a2.STATE
                    group by a1.STATE, a2.STATE 
                    order by totflights DESC"""

        cursor.execute(query)

        result = cursor.fetchall()

        cursor.close()
        conn.close()
        return result

if __name__ == "__main__":
    print(len(DAO.get_all_states(350)))
    print(DAO.get_all_connections())