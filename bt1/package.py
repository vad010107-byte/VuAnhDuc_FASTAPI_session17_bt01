from database import Base
from sqlalchemy import Integer,String,Column,Float
from sqlalchemy.orm import relationship
from packagetruck import package_truck
class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer,primary_key=True,index=True)
    package_code = Column(String(60),unique=True)
    weight = Column(Float)
    warehouse = relationship("Warehouse", back_populates="package")
    waybill = relationship("Waybill",back_populates="package",uselist=False)
    trucks = relationship( "Truck",secondary=package_truck, back_populates="packages")