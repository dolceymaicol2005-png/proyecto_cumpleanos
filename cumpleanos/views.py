from datetime import datetime
from django.shortcuts import render
from django.utils import timezone


def calcular_cumpleanos(request):
    """
    Vista principal que recibe el nombre y la fecha de nacimiento,
    calcula la edad y determina si hoy es el cumpleaños del usuario.
    """
    contexto = {}

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento', '')

        if nombre and fecha_nacimiento_str:
            try:
                # Convertir el texto YYYY-MM-DD a objeto date
                fecha_nac = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()

                # Obtener fecha actual según TIME_ZONE del .env
                hoy = timezone.localdate()

                # Validar que la fecha de nacimiento no sea futura
                if fecha_nac > hoy:
                    contexto['error'] = "La fecha de nacimiento no puede ser posterior a la fecha actual."
                else:
                    # Cálculo exacto de la edad
                    edad = hoy.year - fecha_nac.year - (
                        (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day)
                    )

                    # Verificar si hoy es el cumpleaños (mismo mes y mismo día)
                    es_cumpleanos = (hoy.month == fecha_nac.month) and (hoy.day == fecha_nac.day)

                    contexto.update({
                        'procesado': True,
                        'nombre': nombre,
                        'fecha_nacimiento': fecha_nacimiento_str,
                        'edad': edad,
                        'es_cumpleanos': es_cumpleanos,
                    })
            except ValueError:
                contexto['error'] = "El formato de fecha ingresado no es válido."

    return render(request, 'cumpleanos/index.html', contexto)
