# 🏦 Sistema Bancario

![Python](https://img.shields.io/badge/Python-3-blue)
![Git](https://img.shields.io/badge/Git-Control%20de%20Versiones-orange)
![GitHub](https://img.shields.io/badge/GitHub-Repositorio-black)

---

# 📌 Información del proyecto

**Nombre del proyecto:** Sistema Bancario
**Programa de formación:** Análisis y Desarrollo de Software (ADSO)
**Número de ficha:** 3406451
**Lenguaje de programación:** Python

---

# 👥 Integrantes del proyecto

## 👨‍💻 Felipe Lozano Castrillón

**Responsabilidades:**

* Desarrollo del módulo de gestión de clientes.
* Creación del CRUD completo de clientes.
* Implementación de validaciones de información.
* Manejo de almacenamiento mediante archivos JSON.
* Organización del código utilizando Programación Orientada a Objetos.
* Gestión de ramas y commits mediante Git Flow.

---

## 👩‍💻 Karen Gabriela Barrera Cogollos

**Responsabilidades:**

* Desarrollo del módulo de gestión de cuentas bancarias.
* Implementación de operaciones financieras básicas.
* Creación de funcionalidades para cuentas.
* Integración del módulo de cuentas con el sistema principal.
* Participación en el control de versiones utilizando Git y GitHub.

---

# 📖 Descripción del proyecto

El Sistema Bancario es una aplicación desarrollada en Python que permite administrar información básica de una entidad financiera.

El sistema permite gestionar clientes, crear cuentas bancarias y realizar operaciones como consulta de saldo, consignaciones y retiros.

El proyecto fue desarrollado aplicando principios de Programación Orientada a Objetos (POO), separación de responsabilidades mediante modelos y controladores, almacenamiento persistente mediante archivos JSON y metodología Git Flow para facilitar el trabajo colaborativo.

---

# 🎯 Objetivo general

Desarrollar un sistema de información bancario básico que permita gestionar clientes y cuentas financieras, aplicando buenas prácticas de programación, organización del código y herramientas de control de versiones.

---

# 🎯 Objetivos específicos

* Implementar un módulo CRUD para la gestión de clientes.
* Crear un módulo para administración de cuentas bancarias.
* Aplicar conceptos de Programación Orientada a Objetos.
* Utilizar archivos JSON para almacenar información.
* Implementar una estructura organizada del proyecto.
* Aplicar Git Flow para el trabajo colaborativo.

---

# 🚀 Funcionalidades del sistema

## 👤 Módulo de clientes

El sistema permite:

✅ Registrar clientes.
✅ Listar clientes registrados.
✅ Buscar clientes mediante documento.
✅ Editar información de clientes.
✅ Eliminar clientes.

### Información almacenada:

* Documento.
* Nombre.
* Apellido.
* Fecha de nacimiento.
* Género.
* Correo electrónico.
* Teléfono.
* Dirección.
* Ciudad.

---

# 💳 Módulo de cuentas bancarias

El sistema permite:

✅ Crear cuentas bancarias.
✅ Asociar cuentas con clientes.
✅ Consultar cuentas registradas.
✅ Consultar saldo disponible.

---

# 💰 Operaciones financieras

Actualmente el sistema permite:

✅ Consultar saldo.
✅ Realizar consignaciones.
✅ Realizar retiros.
✅ Validar disponibilidad de saldo.

---

# 🛠️ Tecnologías utilizadas

## Lenguaje

* Python 3.

## Programación

* Programación Orientada a Objetos (POO).

## Almacenamiento

* Archivos JSON.

## Control de versiones

* Git.
* GitHub.
* Git Flow.

---

# 📂 Estructura del proyecto

```text
Sistema-Bancario/

│── main.py
│── README.md
│── .gitignore

│
├── controllers/
│   ├── cliente_controller.py
│   └── cuenta_controller.py

│
├── models/
│   ├── cliente.py
│   └── cuenta.py

│
└── data/
    ├── clientes.json
    └── cuentas.json
```

---

# 🏗️ Arquitectura del sistema

El proyecto utiliza una estructura organizada por capas:

## Models

Contiene las clases principales del sistema.

Ejemplo:

* Cliente.
* Cuenta.

## Controllers

Contiene la lógica del sistema.

Ejemplo:

* Registro de clientes.
* Gestión de cuentas.
* Operaciones bancarias.

## Data

Contiene los archivos utilizados para almacenar información.

Ejemplo:

* clientes.json
* cuentas.json

## Main

Archivo principal encargado de ejecutar la aplicación.

---

# 🌿 Control de versiones Git Flow

Durante el desarrollo se utilizaron diferentes ramas:

## main

Contiene la versión estable y final del proyecto.

## develop

Rama utilizada para integrar funcionalidades antes de pasar a producción.

## feature/registro-clientes

Rama encargada del desarrollo del CRUD de clientes.

## feature/gestion-cuentas

Rama encargada del desarrollo del módulo de cuentas bancarias.

---

# 📥 Instalación y ejecución

## 1. Clonar el repositorio

```bash
git clone https://github.com/felipecastrillom7890-web/Sistema-Bancario.git
```

## 2. Entrar al proyecto

```bash
cd Sistema-Bancario
```

## 3. Ejecutar la aplicación

```bash
python main.py
```

---

# 🖥️ Menú principal del sistema

Al ejecutar el programa se muestran las siguientes opciones:

```text
1. Registrar cliente
2. Listar clientes
3. Buscar cliente
4. Editar cliente
5. Eliminar cliente
6. Crear cuenta
7. Consultar saldo
8. Consignar dinero
9. Retirar dinero
10. Listar cuentas
11. Salir
```

---

# 🧪 Pruebas realizadas

Se realizaron pruebas de funcionamiento:

✅ Registro de clientes.
✅ Consulta de clientes.
✅ Edición y eliminación de información.
✅ Creación de cuentas.
✅ Consulta de saldo.
✅ Consignaciones.
✅ Retiros.

---

# 📸 Evidencias del proyecto

Se incluyen evidencias de:

* Desarrollo del código.
* Ejecución del sistema.
* Manejo de ramas Git.
* Pull Requests.
* Integración de módulos.
* Repositorio GitHub.

---

# 📌 Estado actual del proyecto

El proyecto cuenta actualmente con:

✅ CRUD completo de clientes.
✅ Gestión de cuentas bancarias.
✅ Operaciones financieras básicas.
✅ Persistencia mediante archivos JSON.
✅ Arquitectura organizada.
✅ Trabajo colaborativo mediante Git Flow.

---

# 📚 Conclusión

El desarrollo del Sistema Bancario permitió aplicar conocimientos adquiridos durante la formación ADSO relacionados con programación, estructuras de software, almacenamiento de información y control de versiones.

El proyecto representa una solución organizada para la administración básica de clientes y cuentas bancarias, dejando una base preparada para futuras mejoras y ampliaciones del sistema.
