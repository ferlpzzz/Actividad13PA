students = {}
def show_menu():
    print("-----BIENVENIDO AL SISTEMA DE GESTION ACADEMICA-----")
    print("1. Agregar estudiante")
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
            return True
    except:
        print("Lo sentimos. Ocurrio un error inesperado al agregar al estudiante")

def add_course():
    try:
        if len(students) == 0:
            print("ERROR. No hay estudiantes registrados")
            return
        id_student = input("ID del estudiante: ")
        if id_student not in students:
            print("ERROR. Id no encontrado")
            return
        course = input("Nombre del curso: ")
        if course == "":
            print("ERROR: El nombre del curso no puede estar vacío")
            return
        if course in students[id_student]["cursos"]:
            print("ERROR. El curso ya esta registrado")
            return
        note = float(input('Nota (0-100): '))
        if note < 0 or note > 100:
            print("ERROR. La nota debe estar entre 0 y 100")
            return
        students[id_student]["cursos"][course] = note
        print(f"El curso {course} con nota {note} ha sido agregado exitosamente")
    except ValueError:
        print("ERROR. Ingrese un numero valido para la nota del curso.")
    except:
        print("ERROR. Lo sentimos, ocurrio un error inesperado al agregar curso")

def see_student():
    try:
        if len(students) == 0:
            print("ERROR. No hay estudiantes registrados")
            return
        id_student = input("ID del estudiante: ")
        if id_student not in students:
            print("ERROR: ID no encontrado")
            return
        stud = students[id_student]
        print(f'Nombre: {stud["nombre"]}')
        print(f'Carrera: {stud["carrera"]}')
        if len(stud["cursos"]) > 0:
            print("CURSOS:")
            for course, note in stud["cursos"].items():
                print(f"- {course}: {note}")
        else:
            print("No tiene ningun curso registrado.")
    except:
        print("ERROR. Lo sentimos, ocurrio un error inesperado al consultar estudiante.")

def calculate_average():
    try:
        if len(students) == 0:
            print("ERROR. No hay estudiantes registrados.")
            return
        id_student = input("ID del estudiante: ")
        if id_student not in students:
            print("ERROR. ID no encontrado.")
            return
        course = students[id_student]["cursos"]
        if len(course) == 0:
            print("ERROR. El estudiante no tiene cursos registrados")
            return
        average = sum(course.values()) / len(course)
        print(f"Promedio del estudiante: {average:.2f}")
    except ZeroDivisionError:
        print("ERROR. No se puede dividiro por cero.")
    except:
        print("ERROR. Lo sentimos, ocurrio un error inesperado al calcular promedio.")

def aprobation_verify():
    try:
        if len(students) == 0:
            print("ERROR. No hay estudiantes registrados")
            return
        id_student = input("ID del estudiante: ")
        if id_student not in students:
            print("ERROR. ID no encontrado")
            return
        course = students[id_student]["cursos"]
        if len(course) == 0:
            print("ERROR. El estudiante no tiene cursos registrados aun")
            return
        aprove = 0
        for note in course.values():
            if note >= 61:
                aprove += 1
            total = len(course)
            print(f"Cursos aprobados: {aprove} / {total}")
            if aprove == total:
                print("Felicidades, has aprobado todos los cursos")
            elif aprove == 0:
                print("Mal ahi, no aprobo ningun curso")
            else:
                print("Ha aprobado algunos cursos")
    except:
        print("ERROR. Lo sentimos ocurrio un error inesperado al verificar la aprobacion")

def show_everyone():
    try:
        if len(students) == 0:
            print("Error: No hay estudiantes registrados")
            return
        for id_student, data in students.items():
            print(f"ID: {id_student}")
            print(f"Nombre: {data['nombre']}")
            print(f"Carrera: {data['carrera']}")
            if len(data["cursos"]) > 0:
                print("Cursos:")
                for curso, note in data["cursos"].items():
                    print(f"- {curso}: {note}")
            else:
                print("No tiene cursos registrados")
    except:
        print("Ocurrió un error inesperado al mostrar estudiantes")
while True:
        show_menu()
        option = input("Seleccione una opcion: (1-7): ")
        match option:
            case "1":
                add_student()
            case "2":
                add_course()
            case "3":
                see_student()
            case "4":
                calculate_average()
            case "5":
                aprobation_verify()
            case "6":
                show_everyone()
            case '7':
                print("Gracias por usar nuestro sistema, hasta pronto :)")
                break
            case _:
                print("ERROR. Opcion no valida")

