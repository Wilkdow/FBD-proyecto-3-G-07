/* global use, db */
// MongoDB Playground
// Use Ctrl+Space inside a snippet or a string literal to trigger completions.

const database = 'ISIS2304J10202610';

// The current database to use.
use(database);

db.createCollection("resenas", {
   validator: {
      $jsonSchema: {
         bsonType: "object",
         required: ["hotel_id", "cliente_id", "reserva_id", "calificacion", "texto", "fecha_creacion", "estado", "destacada", "votos_count"],
         properties: {
            _id: { bsonType: "objectId" },
            hotel_id: { bsonType: "int" },
            cliente_id: { bsonType: "int"},
            reserva_id: { bsonType: "int"},
            calificacion: { bsonType: "int", minimum: 1, maximum: 5 },
            texto: { bsonType: "string", minLength: 1 },
            fecha_creacion: { bsonType: "date" },
            fecha_modificacion: { bsonType: "date" },
            destacada: { bsonType: "bool" },
            estado: { 
               bsonType: "string", 
               enum: ["publicada", "eliminada"],
               description: "Estado actual de la reseña"
            },
            votos_count: { bsonType: "int", minimum: 0 },
            respuesta: {
               bsonType: "object",
               required: ["texto", "fecha", "admin_id"],
               properties: {
                  texto: { bsonType: "string", minLength: 1 },
                  fecha: { bsonType: "date" },
                  admin_id: { bsonType: "int" }
               }
            }
         },
         additionalProperties: false
      }
   },
   validationLevel: "strict",
   validationAction: "error"
});

db.createCollection("votos_utilidad", {
   validator: {
      $jsonSchema: {
         bsonType: "object",
         required: ["resena_id", "cliente_id", "fecha"],
         properties: {
            _id: { bsonType: "objectId" },
            resena_id: { bsonType: "objectId" },
            cliente_id: { bsonType: "int" },
            fecha: { bsonType: "date" }
         },
         additionalProperties: false
      }
   },
   validationLevel: "strict",
   validationAction: "error"
});