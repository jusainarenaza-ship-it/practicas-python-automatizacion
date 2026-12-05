# 🏭 Python aplicado a Automatización y Robótica Industrial

¡Hola! 👋 Soy estudiante de **FP en Automatización y Robótica Industrial**, construyendo una base sólida en programación con **Python** (preparación certificación **PCEP**) orientada a la **Industria 4.0**, comunicación con PLCs, robótica (ROS) y Gemelos Digitales.

En este repositorio documento mis ejercicios de lógica de programación y simulaciones prácticas aplicadas a entornos industriales.

---

## 📂 Proyectos y Ejercicios incluidos

### 1. [`simulacion_plc_bits.py`](./simulacion_plc_bits.py)
Simulación de la lógica de control de un autómata programable (PLC) utilizando **operadores a nivel de bits (*bitwise*)** en Python:
* **Lectura de entradas (`&`):** Filtrado de sensores digitales (`IB0`) mediante máscaras de bits sin interferencias de otras señales del módulo.
* **Activación segura / SET (`|`):** Encendido de actuadores específicos (`QB0`) manteniendo intacto el estado de otras salidas activas (como cintas transportadoras).
* **Desactivación / RESET (`& ~`):** Apagado selectivo de salidas mediante complemento a uno.
* **Prioridad de Seguridad:** Implementación de lógica de bloqueo prioritario ante activación de seta de emergencia (`I0.0`).

---

## 🛠️ Tecnologías y conceptos en aprendizaje
* **Lenguajes:** Python 3 (Control de flujo, manipulación de bits, estructuras de datos).
* **Automatización:** Lógica de PLCs, direccionamiento de E/S digitales, seguridad industrial.
* **Próximos pasos:** Protocolos industriales en Python (`Modbus`, `OPC UA`, `Snap7`), visión artificial y simulación robótica.
