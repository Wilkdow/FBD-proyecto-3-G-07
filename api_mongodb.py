from pymongo import MongoClient
from datetime import datetime

MONGO_URI = ''
client = MongoClient(MONGO_URI)
db = client.get_database('ISIS2304J10202610')
resenas = db.get_collection('resenas')

def req_funcional_1(start_date: datetime, end_date: datetime):
    return resenas.aggregate([
        {'$match': {
            'fecha_creacion': {
                '$gte': start_date,
                '$lte': end_date
            }
        }},
        {'$group':{
            '_id': '$hotel_id',
            'promedio_calificaciones': {
                '$avg': '$calificacion'
            }
        }},
        {'$sort': {
            'promedio_calificaciones': -1
        }},
        {'$limit': 10}
    ])
    
def req_funcional_2(hotel_id: int, anio: int):
    return resenas.aggregate([
        {'$set': {
            'mes': {'$month': '$fecha_creacion'}
        }},
        {'$match': {
            'anio': anio,
            'hotel_id': hotel_id
        }},
        {'$group': {
            '_id': '$mes',
            'promedio_calificaciones': {
                '$avg': '$calificacion'
            }
        }}
    ])
    
def req_funcional_3(hotel_id: int):
    return resenas.aggregate([
        {'$match': {
            'hotel_id': hotel_id
        }},
        {'$group': {
            '_id': None,
            'promedio_calificaciones': {
                '$avg': '$calificacion'
            },
            'total_resenas': {'$sum': 1},
            "resp_admin": {"$sum": {"$cond": [{'$ne': ['$respuesta', None]}, 1, 0]}},
            "destacadas": {"$sum": {"$cond": ["$destacada", 1, 0]}}
        }},
        {'$project': {
            '_id': 0, 'hotel_id': '$_id', 'promedio_calificaciones': 1, 'total_resenas': 1, 
            'porcentaje_resp_admin': {
                '$multiply': [
                    {'$divide': ['$resp_admin', '$total_resenas']}, 100
                ]
            },
            'porcentaje_destacadas': {
                '$multiply': [
                    {'$divide': ['$destacadas', '$total_resenas']}, 100
                ]
            }
        }}
    ])