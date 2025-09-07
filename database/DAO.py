from database.DB_connect import DBConnect
from classi import Circuito


class DAO():

    @staticmethod
    def getAllNodes():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT c.circuitId, c.circuitRef, c.name, c.location, c.country, 
                            c.lat, c.lng, c.alt, c.url, r.year, r.raceId
                    from circuits as c
                    join races as r on c.circuitId = r.circuitId"""
        cursor.execute(query)

        res = []
        for row in cursor:
            if any(c.circuitId == row["circuitId"] for c in row):
                res[len(res)].raceId.append([row["raceId"], row["year"]])
            else:
                Circuito(
                    circuitId=row["circuitId"],
                    circuitRef=row["circuitRef"],
                    name=row["name"],
                    location=row["location"],
                    country=row["country"],
                    lat=row["lat"],
                    lng=row["lng"],
                    alt=row["alt"],
                    url=row["url"],
                    raceIdYear=[[row["raceId"], row["year"]]]
                )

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
                    having r.year > %s and r.year  %s
                    """
        cursor.execute(query, (d1, d2))

        res = []
        for row in cursor:
            if any(c.circuitId == row["circuitId"] for c in row):
                res[len(res)].raceId.append([row["raceId"], row["year"]])
            else:
                Circuito(
                    circuitId=row["circuitId"],
                    circuitRef=row["circuitRef"],
                    name=row["name"],
                    location=row["location"],
                    country=row["country"],
                    lat=row["lat"],
                    lng=row["lng"],
                    alt=row["alt"],
                    url=row["url"],
                    raceIdYear=[[row["raceId"], row["year"]]]
                )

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
            res.append(row["year"])

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getPilots(corse):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT driverId, position, raceId
                        from result
                        where position is not null
                        order by position ASC"""
        cursor.execute(query)

        res = []
        for row in cursor:
            if row["raceId"] in corse:
                res.append(row)

        cursor.close()
        cnx.close()
        return res

