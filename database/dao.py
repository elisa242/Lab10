from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    from database.DB_connect import DBConnect

    @staticmethod
    def get_all_filiali():
        """Restituisce tutte le filiali presenti nella tabella filiale."""
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                FROM filiale
            """
        try:
            cursor.execute(query)
            result = cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_collegamenti_aggregati():
        """
        Aggrega i bonifici tra coppie di filiali (indipendentemente da A->B o B->A)
        calcolando somma degli importi e numero complessivo di bonifici.
        """
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT
                    LEAST(id_filiale_origine, id_filiale_destinazione) AS f1_id,
                    GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2_id,
                    SUM(importo) AS somma_importi,
                    COUNT(*) AS num_bonifici,
                    AVG(importo) AS importo_medio
                FROM bonifico
                WHERE id_filiale_origine IS NOT NULL
                  AND id_filiale_destinazione IS NOT NULL
                  AND id_filiale_origine <> id_filiale_destinazione
                GROUP BY
                    LEAST(id_filiale_origine, id_filiale_destinazione),
                    GREATEST(id_filiale_origine, id_filiale_destinazione)
            """
        try:
            cursor.execute(query)
            result = cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
        return result
