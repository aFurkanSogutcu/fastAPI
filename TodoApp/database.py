from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:1234@localhost/TodoApplicationDatabase'
# postgresql için 'postgresql://postgres:1234   @localhost/TodoApplicationDatabase'
# mysql için 'mysql+pymysql://:1234   @localhost/TodoApplicationDatabase'
# sqlite için sqlite:///./todosapp.db yazılır.
# todosapp.db silinebilir sqlite3 kullanmayacaksan

engine = create_engine(SQLALCHEMY_DATABASE_URL) 
# , connect_args={'check_same_thread': False} parametresi sadece sqlite için kullanılır

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()  


