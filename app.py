import signal
import time

app_running = True


def graceful_shutdown(signum, frame):
    """Se ejecuta cuando llega SIGTERM (Kubernetes) o Ctrl+C (SIGINT)."""
    global app_running
    print("\n⏹️  Señal de cierre recibida. Cerrando app limpiamente...")
    app_running = False


signal.signal(signal.SIGTERM, graceful_shutdown)
signal.signal(signal.SIGINT, graceful_shutdown)


def despedida(nombre):
    return f"Adiós, {nombre}!"


if __name__ == "__main__":
    print("🚀 App iniciada. Presiona Ctrl+C para detener...")
    print(despedida("DevOps"))
    print("\n📱 App en espera (escuchando señales)...")

    try:
        while app_running:
            time.sleep(1)
    except KeyboardInterrupt:
        pass

    print("✅ App finalizada correctamente")
