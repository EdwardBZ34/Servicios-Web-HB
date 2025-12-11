from flask_restful import Resource

# Vamos a crear Recursos - Para nosotros poder crear recursos
# lo haremos a través de clases y objetos
class HolaMundo(Resource):
    # Los recursos van a poder ejecutar dos acciones -> métodos
    def get(self):
        return {'hola': 'hola mundo'}

# Será un recurso
class PantallaInicio(Resource):
    def get(self):
        return 'Hola esto será la página de inicio :D'


class Despedida(Resource):
    def get(self):

        print('Esto es un texto de prueba')
        return 'Adios'