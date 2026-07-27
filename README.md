# 🏦 Sistema Bancario

## 📌 Información del proyecto

**Nombre del proyecto:** Sistema Bancario  
**Programa:** Análisis y Desarrollo de Software (ADSO)  
**Número de ficha:** 3406451  

---

## 👥 Integrantes

### 👨‍💻 Felipe Lozano Castrillón

**Rol dentro del proyecto:**

- Desarrollo del módulo de clientes.
- Creación del CRUD de clientes.
- Implementación del almacenamiento de información mediante archivos JSON.
- Manejo de ramas y commits utilizando Git Flow.


### 👩‍💻 Karen Gabriela Barrera Cogollos

**Rol dentro del proyecto:**

- Desarrollo del módulo de gestión de cuentas.
- Integración de funcionalidades del sistema.
- Participación en el control de versiones utilizando Git y GitHub.


---

# 📖 Descripción del proyecto

El Sistema Bancario es una aplicación desarrollada en Python que permite gestionar procesos básicos de una entidad financiera.

El sistema fue creado aplicando Programación Orientada a Objetos (POO), almacenamiento de información mediante archivos JSON y control de versiones con Git Flow para permitir el trabajo colaborativo entre los integrantes del equipo.

El objetivo principal es administrar clientes, cuentas bancarias y operaciones financieras básicas dentro de un sistema organizado y funcional.


---

# 🎯 Objetivo general

Desarrollar un sistema de información bancario básico que permita gestionar clientes y cuentas, aplicando buenas prácticas de programación, organización del código y trabajo colaborativo mediante herramientas de control de versiones.


---

# 🚀 Funcionalidades del sistema

## 👤 Gestión de clientes

El sistema permite:

✅ Registrar clientes.  
✅ Consultar clientes registrados.  
✅ Buscar clientes por documento.  
✅ Editar información de clientes.  
✅ Eliminar clientes.  


Información almacenada del cliente:

- Documento.
- Nombre.
- Apellido.
- Fecha de nacimiento.
- Género.
- Correo electrónico.
- Teléfono.
- Dirección.
- Ciudad.


---

## 💳 Gestión de cuentas

El sistema permite:

✅ Crear cuentas bancarias.  
✅ Asociar cuentas a clientes.  
✅ Consultar información de cuentas.


---

## 💰 Operaciones bancarias

Funcionalidades proyectadas:

✅ Consulta de saldo.  
✅ Consignaciones.  
✅ Retiros.  
✅ Transferencias.


---

# 🛠️ Tecnologías utilizadas

- Python 3.
- Programación Orientada a Objetos (POO).
- Archivos JSON para almacenamiento de datos.
- Git.
- GitHub.
- Metodología Git Flow.


---

# 📂 Estructura del proyecto
Sistema-Bancario/

│── main.py

│── models/
│ ├── cliente.py
│ └── cuenta.py

│── controllers/
│ ├── cliente_controller.py
│ └── cuenta_controller.py

│── data/
│ ├── clientes.json
│ └── cuentas.json

│── README.md

---

# 🌿 Control de versiones Git Flow

Para el desarrollo del proyecto se utilizó la metodología Git Flow.

## Ramas utilizadas:

### main

Contiene las versiones estables y listas para entrega del sistema.


### develop

Rama utilizada para integrar las funcionalidades desarrolladas por los integrantes.


### feature/registro-clientes

Rama encargada del desarrollo del módulo CRUD de clientes.


### feature/gestion-cuentas

Rama encargada del desarrollo del módulo de cuentas bancarias.


---

# 📥 Instalación del proyecto

## 1. Clonar el repositorio

```bash
git clone https://github.com/felipecastrillom7890-web/Sistema-Bancario.git