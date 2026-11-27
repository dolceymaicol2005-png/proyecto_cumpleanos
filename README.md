# Proyecto Calcular Cumpleaños (Django + .env + pruebas unitarias)

SENA • CEAI • Tecnología en Análisis y Desarrollo de Software

## Instalación
```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
copy .env.example .env         # Windows  (Linux/macOS: cp .env.example .env)
```

## Uso
```bash
python manage.py migrate
python manage.py test cumpleanos
python manage.py runserver
```
