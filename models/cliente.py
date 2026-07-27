class Cliente:

    def __init__(self, documento, nombre, apellido, fecha_nacimiento,
                 genero, correo, telefono, direccion, ciudad):

        self.documento = documento
        self.nombre = nombre
        self.apellido = apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.genero = genero
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion
        self.ciudad = ciudad

    def to_dict(self):
        return {
            "documento": self.documento,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "fecha_nacimiento": self.fecha_nacimiento,
            "genero": self.genero,
            "correo": self.correo,
            "telefono": self.telefono,
            "direccion": self.direccion,
            "ciudad": self.ciudad
        }
