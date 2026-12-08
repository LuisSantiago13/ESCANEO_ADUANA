# ESCANEO_ADUANA

Aplicación de escritorio para comparar tres lecturas de códigos QR y mostrar si los datos coinciden. La interfaz está en español y está diseñada para usarse con un lector QR que escriba el contenido como teclado.

## ¿Qué hace?

1. Escanea el primer código QR en el campo **Escanea el código QR 1**.
2. Al presionar `Enter`, la aplicación pasa al segundo campo.
3. Escanea el segundo código y luego el tercero, presionando `Enter` después de cada lectura.
4. La aplicación compara los tres textos completos:
   - Si los tres son iguales, muestra **CONTENEDOR CORRECTO** en verde.
   - Si alguno es distinto, muestra **ERROR CONTENEDOR / ETIQUETA** en rojo.
5. Después de cinco segundos, limpia los campos y queda lista para otra verificación.

> La comparación es literal: los tres códigos deben contener exactamente el mismo texto.

## Diagrama de flujo

```mermaid
flowchart TD
    A([Iniciar aplicación]) --> B[Mostrar ventana y enfocar campo QR 1]
    B --> C[Escanear QR 1 y presionar Enter]
    C --> D[Deshabilitar campo 1 y enfocar campo QR 2]
    D --> E[Escanear QR 2 y presionar Enter]
    E --> F[Deshabilitar campo 2 y enfocar campo QR 3]
    F --> G[Escanear QR 3 y presionar Enter]
    G --> H{¿Los tres códigos son iguales?}
    H -- Sí --> I[Mostrar resultado correcto en verde]
    H -- No --> J[Mostrar error en rojo]
    I --> K[Esperar 5 segundos]
    J --> K
    K --> L[Limpiar y habilitar los campos]
    L --> B
    B --> M[Presionar SALIR]
    M --> N([Cerrar aplicación])
```

## Requisitos

- Windows para ejecutar la versión empaquetada configurada por el proyecto.
- Python 3 instalado para ejecutar desde el código fuente.
- Un lector QR configurado para escribir el resultado en el campo activo y enviar `Enter` al terminar cada lectura.

## Ejecutar desde el código fuente

Abre una terminal en la carpeta del proyecto e instala Pillow:

```bash
python -m pip install Pillow
```

Tkinter normalmente viene incluido en la instalación de Python para Windows. Luego ejecuta:

```bash
python ADUANA.py
```

La aplicación usa estos archivos de imagen, que deben permanecer junto a `ADUANA.py` al ejecutar desde el código fuente:

- `fondo.jpg` — imagen de fondo.
- `logo.png` — logotipo.
- `ok.png` — imagen del resultado correcto.
- `error.png` — imagen del resultado con error.

## Crear la aplicación para Windows

El proyecto incluye `ADUANA.spec`, una configuración de PyInstaller que empaqueta el programa y sus imágenes. Instala PyInstaller y construye desde la raíz del proyecto:

```bash
python -m pip install pyinstaller Pillow
pyinstaller ADUANA.spec
```

La configuración genera una carpeta de distribución `dist/SmartCustoms` con el ejecutable y los archivos necesarios. Ejecuta `SmartCustoms.exe` desde esa carpeta. No muevas el ejecutable fuera de ella sin copiar también sus dependencias.

## Controles y presentación

- Ventana sin bordes de 1920 × 1080 píxeles.
- Usa `Enter` para avanzar entre lecturas.
- Usa el botón **SALIR** para cerrar la aplicación.
- El resultado desaparece automáticamente después de cinco segundos y los campos se reinician.

## Solución de problemas

- **No aparece una imagen o la aplicación no inicia:** comprueba que los archivos de imagen requeridos estén en la carpeta del programa; si ejecutas el código fuente, deben estar junto a `ADUANA.py`.
- **La aplicación muestra error aunque los códigos parezcan iguales:** verifica que el lector no haya agregado espacios, saltos de línea u otros caracteres distintos en alguna lectura.
- **El lector no avanza al siguiente campo:** comprueba que esté configurado para enviar `Enter` al finalizar cada lectura.
- **La ventana no cabe en la pantalla:** la interfaz está fijada a 1920 × 1080 y no permite cambiar el tamaño.

## Archivos principales

- `ADUANA.py` — interfaz, flujo de lectura y comparación.
- `ADUANA.spec` — configuración de empaquetado con PyInstaller.
- `fondo.jpg`, `logo.png`, `ok.png`, `error.png` — imágenes utilizadas por la interfaz.
- `icono.ico` — icono configurado para el ejecutable.
