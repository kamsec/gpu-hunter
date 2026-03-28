
# not used, leaving just for reference

from settings import DATABASES
from django.conf import settings
settings.configure(DATABASES=DATABASES) # TODO spent 2h to figure that line out, keep this file somewhere
from django.db import connection
from django.db.utils import ProgrammingError

class DatabaseNotPopulated(Exception):
    pass

def check_initial_tables():
    with connection.cursor() as cursor:
        try:
            cursor.execute("SELECT * FROM backend_price LIMIT 1")
            row = cursor.fetchone()
            if len(row) == 0:
                raise DatabaseNotPopulated
            else:
                print('backend_price table exists and is populated')
        except ProgrammingError as e:
            print(f'Error during accessing database: {str(e)[:30]}...')
        except DatabaseNotPopulated as e:
            print(f'DatabaseNotPopulated: {str(e)[:30]}...')
        except Exception as e:
            raise e
# check_initial_tables()



# for bash:

# cat <<EOF | python
# from backend.settings import DATABASES
# from django.conf import settings
# settings.configure(DATABASES=DATABASES)
# from django.db import connection
# from django.db.utils import ProgrammingError

# class DatabaseNotPopulated(Exception):
#     pass

# def check_initial_tables():
#     with connection.cursor() as cursor:
#         try:
#             cursor.execute("SELECT * FROM backend_price LIMIT 1")
#             row = cursor.fetchone()
#             if len(row) == 0:
#                 raise DatabaseNotPopulated
#             else:
#                 print('backend_price table exists and is populated')
#         except ProgrammingError as e:
#             print(f'Error during accessing database: {str(e)[:30]}...')
#         except DatabaseNotPopulated as e:
#             print(f'DatabaseNotPopulated: {str(e)[:30]}...')
#         except Exception as e:
#             raise e

# check_initial_tables()
# EOF