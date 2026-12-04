"""Regresión de los hallazgos de la revisión del profesor."""

from copy import deepcopy
import unittest

from interfaz import AplicacionBiblioteca
from modelos import Biblioteca, DISPONIBLE, ErrorBiblioteca, PRESTADO
from test_interfaz import PaginaPrueba, textos


ISBN_A = "1234567890"
ISBN_B = "1234567890123"
ID_CLIENTE = "AB-123"


def estado(biblioteca):
    return deepcopy((biblioteca.libros, biblioteca.clientes, biblioteca.prestamos))


class PruebasFormatosYExistencia(unittest.TestCase):
    def setUp(self):
        self.b = Biblioteca()

    def test_isbn_acepta_diez_o_trece_digitos_y_recorta_bordes(self):
        for isbn in (ISBN_A, ISBN_B):
            with self.subTest(isbn=isbn):
                libro = self.b.registrar_libro("Libro", "Autor", f" {isbn} ")
                self.assertEqual(libro.isbn, isbn)
                self.assertEqual(libro.estado, DISPONIBLE)

    def test_isbn_rechaza_formatos_invalidos_sin_mutar(self):
        for isbn in ("1" * 9, "1" * 11, "1" * 12, "1" * 14, "123456789X",
                     "12345 67890", "12345-67890", "١٢٣٤٥٦٧٨٩٠", "１２３４５６７８９０"):
            with self.subTest(isbn=isbn):
                previo = estado(self.b)
                with self.assertRaisesRegex(ErrorBiblioteca, "10 o 13 dígitos"):
                    self.b.registrar_libro("Libro", "Autor", isbn)
                self.assertEqual(estado(self.b), previo)

    def test_id_libre_admite_letras_numeros_y_guiones_sin_patron_nacional(self):
        for identificador in ("8-123-456", "AB1234567", "12345678", "PE-123", "id-uno", "Ñ12-AB"):
            with self.subTest(identificador=identificador):
                cliente = self.b.registrar_cliente("Ana", "Ejemplo", f" {identificador} ")
                self.assertEqual(cliente.cedula, identificador)

    def test_id_rechaza_espacios_internos_y_signos_no_admitidos(self):
        for identificador in ("AB 123", "AB\t123", "AB\n123", "AB/123", "AB.123", "AB_123", "AB🙂123"):
            with self.subTest(identificador=identificador):
                previo = estado(self.b)
                with self.assertRaisesRegex(ErrorBiblioteca, "letras, números y guiones"):
                    self.b.registrar_cliente("Ana", "Ejemplo", identificador)
                self.assertEqual(estado(self.b), previo)

    def test_todos_los_campos_rechazan_solo_espacios_sin_mutar(self):
        for metodo, datos in (
            (self.b.registrar_libro, ["Libro", "Autor", ISBN_A]),
            (self.b.registrar_cliente, ["Ana", "Ejemplo", ID_CLIENTE]),
        ):
            for posicion in range(3):
                with self.subTest(metodo=metodo.__name__, posicion=posicion):
                    valores = datos.copy()
                    valores[posicion] = " \t\n "
                    previo = estado(self.b)
                    with self.assertRaisesRegex(ErrorBiblioteca, "Campos obligatorios faltantes"):
                        metodo(*valores)
                    self.assertEqual(estado(self.b), previo)

    def test_cliente_inexistente_no_presta_ni_cambia_estado(self):
        self.b.registrar_libro("Libro", "Autor", ISBN_A)
        self.b.registrar_cliente("Ana", "Ejemplo", ID_CLIENTE)
        previo = estado(self.b)
        with self.assertRaisesRegex(ErrorBiblioteca, "El cliente seleccionado no existe"):
            self.b.prestar(ISBN_A, "INEXISTENTE")
        self.assertEqual(estado(self.b), previo)

    def test_libro_inexistente_no_crea_asociacion(self):
        self.b.registrar_libro("Libro", "Autor", ISBN_A)
        self.b.registrar_cliente("Ana", "Ejemplo", ID_CLIENTE)
        previo = estado(self.b)
        with self.assertRaisesRegex(ErrorBiblioteca, "El libro seleccionado no existe"):
            self.b.prestar("9999999999", ID_CLIENTE)
        self.assertEqual(estado(self.b), previo)


class PruebasCancelacionYDevolucion(unittest.TestCase):
    def setUp(self):
        self.app = AplicacionBiblioteca(PaginaPrueba())
        self.app.biblioteca.registrar_libro("Libro A", "Autor A", ISBN_A)
        self.app.biblioteca.registrar_libro("Libro B", "Autor B", ISBN_B)
        self.app.biblioteca.registrar_cliente("Ana", "Ejemplo", ID_CLIENTE)
        self.app.refrescar()

    def prestar(self):
        vista = self.app.prestamos
        vista.libro.value = ISBN_A
        vista.cliente.value = ID_CLIENTE
        vista.cliente.on_select(None)
        vista.boton.on_click(None)

    def assert_menu_sin_cambios(self, previo):
        self.assertIs(self.app.contenido.content, self.app.inicio)
        self.assertEqual(self.app.titulo.value, "Menú principal")
        self.assertEqual(estado(self.app.biblioteca), previo)
        self.assertIn("Operación cancelada", self.app.mensaje.value)

    def test_cancelar_registro_de_libro_o_cliente_limpia_sin_guardar(self):
        for vista in (self.app.libros, self.app.clientes):
            with self.subTest(vista=vista):
                previo = estado(self.app.biblioteca)
                for campo in vista.campos:
                    campo.value = "Borrador"
                vista.boton_cancelar.on_click(None)
                self.assertTrue(all(c.value == "" for c in vista.campos))
                self.assert_menu_sin_cambios(previo)

    def test_cancelar_tras_error_de_registro_no_guarda(self):
        for vista in (self.app.libros, self.app.clientes):
            with self.subTest(vista=vista):
                previo = estado(self.app.biblioteca)
                for campo in vista.campos:
                    campo.value = " "
                vista.boton.on_click(None)
                self.assertIn("Campos obligatorios", self.app.mensaje.value)
                vista.boton_cancelar.on_click(None)
                self.assert_menu_sin_cambios(previo)

    def test_cancelar_prestamo_valido_no_presta(self):
        previo = estado(self.app.biblioteca)
        vista = self.app.prestamos
        vista.libro.value = ISBN_A
        vista.cliente.value = ID_CLIENTE
        vista.cliente.on_select(None)
        self.assertFalse(vista.boton.disabled)
        vista.boton_cancelar.on_click(None)
        self.assertIsNone(vista.libro.value)
        self.assertIsNone(vista.cliente.value)
        self.assertTrue(vista.boton.disabled)
        self.assert_menu_sin_cambios(previo)

    def test_cliente_y_libro_inexistentes_muestran_error_y_permiten_cancelar(self):
        for isbn, cedula, mensaje in (
            (ISBN_A, "INEXISTENTE", "El cliente seleccionado no existe"),
            ("9999999999", ID_CLIENTE, "El libro seleccionado no existe"),
        ):
            with self.subTest(isbn=isbn, cedula=cedula):
                previo = estado(self.app.biblioteca)
                self.app.prestamos.libro.value = isbn
                self.app.prestamos.cliente.value = cedula
                self.app.prestamos.prestar(None)
                self.assertIn(mensaje, self.app.mensaje.value)
                self.app.prestamos.boton_cancelar.on_click(None)
                self.assert_menu_sin_cambios(previo)

    def test_prestamo_confirma_libro_y_cliente(self):
        self.prestar()
        self.assertEqual(self.app.mensaje.value, "Préstamo realizado: Libro A → Ana Ejemplo.")
        self.assertTrue(self.app.aviso.visible)

    def test_registros_tienen_confirmacion_explicita(self):
        for vista, valores, esperado in (
            (self.app.libros, ("Libro C", "Autor C", "9999999999"), "Libro registrado correctamente"),
            (self.app.clientes, ("Luis", "Ejemplo", "ID-2"), "Cliente registrado correctamente"),
        ):
            for campo, valor in zip(vista.campos, valores):
                campo.value = valor
            vista.boton.on_click(None)
            self.assertIn(esperado, self.app.mensaje.value)
            self.assertTrue(self.app.aviso.visible)

    def test_sin_prestamos_no_se_habilita_devolucion(self):
        vista = self.app.prestamos
        self.assertEqual(vista.libro_devolver.options, [])
        self.assertTrue(vista.libro_devolver.disabled)
        self.assertTrue(vista.boton_devolver.disabled)

    def test_devolucion_refresca_inventario_asociacion_y_selectores(self):
        self.prestar()
        vista = self.app.prestamos
        self.assertEqual([o.key for o in vista.libro_devolver.options], [ISBN_A])
        vista.libro_devolver.value = ISBN_A
        vista.libro_devolver.on_select(None)
        self.assertFalse(vista.boton_devolver.disabled)
        vista.boton_devolver.on_click(None)
        self.assertEqual(self.app.biblioteca.buscar_libro(ISBN_A).estado, DISPONIBLE)
        self.assertIsNone(self.app.biblioteca.prestamo_de(ISBN_A))
        self.assertEqual({o.key for o in vista.libro.options}, {ISBN_A, ISBN_B})
        self.assertEqual(vista.libro_devolver.options, [])
        self.assertTrue(vista.boton_devolver.disabled)
        self.assertIn("Devolución realizada: Libro A", self.app.mensaje.value)
        self.assertNotIn(PRESTADO, textos(self.app.libros))
        self.assertNotIn("Cliente: Ana Ejemplo", textos(self.app.libros))
        self.assertIn("Todavía no hay préstamos activos.", textos(vista.lista))
        self.prestar()
        self.assertEqual(len(self.app.biblioteca.prestamos), 1)

    def test_cancelar_devolucion_conserva_prestamo_activo(self):
        self.prestar()
        previo = estado(self.app.biblioteca)
        vista = self.app.prestamos
        vista.libro_devolver.value = ISBN_A
        vista.libro_devolver.on_select(None)
        vista.cancelar_devolucion.on_click(None)
        self.assertIsNone(vista.libro_devolver.value)
        self.assertTrue(vista.boton_devolver.disabled)
        self.assert_menu_sin_cambios(previo)

    def test_devolucion_invalida_no_cambia_datos_y_permite_cancelar(self):
        self.prestar()
        for isbn in (None, "NO-EXISTE", ISBN_B):
            with self.subTest(isbn=isbn):
                previo = estado(self.app.biblioteca)
                self.app.prestamos.libro_devolver.value = isbn
                self.app.prestamos.devolver(None)
                self.assertIn("no tiene un préstamo activo", self.app.mensaje.value)
                self.app.prestamos.cancelar_devolucion.on_click(None)
                self.assert_menu_sin_cambios(previo)


if __name__ == "__main__":
    unittest.main()
