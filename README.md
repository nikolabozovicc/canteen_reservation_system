# Canteen Reservation System

Flask + SQLAlchemy (SQLite in-memory)

Ovaj projekat implementira REST API za menze, studente i rezervacije, prema zahtevima testnog projekta. Aplikacija koristi Python Flask, SQLAlchemy ORM, SQLite, Blueprint arhitekturu i servisni sloj. Baza je in-memory SQLite, resetuje se pri svakom restartu.

## Tehnologije


| Tehnologija                 | Verzija |
| --------------------------- | ------- |
| Python                      | 3.9+    |
| Flask                       | 3.x     |
| Flask-SQLAlchemy            | 3.x     |
| SQLAlchemy Core/ORM         | 2.x     |
| SQLite (in-memory)          | ugradjen |
| Postman (kolekcija testova) | opciono |

## Instalacija i podešavanje okruženja

### 1. Kloniranje repo-a
```
git clone https://github.com/nikolabozovicc/canteen_reservation_system.git
cd canteen_reservation_system
```
### 2. Kreiranje virtualnog okruženja
```
python -m venv venv
```
### 3. Aktivacija
Windows
```
venv\Scripts\activate
```
Linux/macOS
```
source venv/bin/activate
```
### 4. Instaliranje dependencija
```
pip install -r requirements.txt
```
### 5. Pokretanje aplikacije
```
python app.py
```
Aplikacija startuje na:
```
http://127.0.0.1:5000
```
### 6. Pokretanje Postman testova
1. Pokrenuti aplikaciju (port 5000)

2. U Postman-u:

- Import kolekcije: canteen.postman_collection.json

- Import environment: canteen.postman_environment.json

3. U environment-u podesiti:
```
baseURL = http://127.0.0.1:5000
```
4. Kliknuti Run Collection
