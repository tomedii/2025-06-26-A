from database.DB_connect import DBConnect
from classi import Circuito


class DAO():

    @staticmethod
    def getAllNodes():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT c.circuitId, c.circuitRef, c.circuitRef, c.name, c.location, c.country, 
                            c.lat, c.Ing, c.alt, c.url, r.year, r.raceId
                    from circuits as c
                    join races as r on c.circuitId = r.circuitId
                    group by c.circuitId"""
        cursor.execute(query)

        res = []
        for row in cursor:
            try:
                res.append(Circuito(**row))
            except Exception:
                pass

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllCircuits(d1, d2):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT c.circuitId, c.circuitRef, c.circuitRef, c.name, c.location, c.country, 
                            c.lat, c.lng, c.alt, c.url, r.year, r.raceId
                    from circuits as c
                    join races as r on c.circuitId = r.circuitId
                    group by c.circuitId
                    having r.year > %s and r.year  %s
                    """
        cursor.execute(query)

        res = []
        for row in cursor:
            try:
                res.append(Circuito(**row))
            except Exception:
                pass

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllDates():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT year
                    from races
                    order by year ASC"""
        cursor.execute(query)

        res = []
        for row in cursor:
            res.append(row)

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getPilots(corse):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT driverId, position, raceId
                        from result
                        group by raceId
                        order by position ASC"""
        cursor.execute(query)

        res = []
        for row in cursor:
            if row["raceId"] in corse:
                res.append(row)

        cursor.close()
        cnx.close()
        return res

