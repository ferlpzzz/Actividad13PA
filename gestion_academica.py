students = {}
def show_menu():
    print("-----BIENVENIDO AL SISTEMA DE GESTION ACADEMICA-----")
    print("1-Agregar estudiante")
    print("2. Agregar curso con nota")
    print("3. Consultar estudiante")
    print("4. Calcular promedio de estudiante")
    print("5. Verificar aprobación")
    print("6. Mostrar todos los estudiantes")
    print("7. Salir")

def add_student():
    try:
        while True:
            id_student = input("ID del estudiante: ")
            if not id_student:
                print("ERROR. El ID no puede estar vacio")
                return
            if id_student in students:
                print("ERROR. Este ID ya existe")
                return
            name = input("Nombre completo: ")
            if name == "":
                print("ERROR. El nombre no puede estar vacio")
                return
            career = input("Carrera: ")
            if career == '':
                print("ERROR. La carrera no puede estar vacia")
                return
            students[id_student] = {
                "nombre" : name,
                'carrera' : career,
                'cursos' : {}
            }
            print(f"El estudiante {name} ha sido registrado exitosamente.")
    except:
        print("Lo sentimos. Ocurrio un error inesperado al agregar al estudiante")

