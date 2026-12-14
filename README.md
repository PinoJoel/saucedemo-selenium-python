# SauceDemo E2E Automation Suite (Selenium + Python + Pytest + POM)

[![Selenium Python E2E CI](https://github.com/PinoJoel/saucedemo-selenium-python/actions/workflows/selenium.yml/badge.svg)](https://github.com/PinoJoel/saucedemo-selenium-python/actions/workflows/selenium.yml)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![CI/CD](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white)

Suite de automatización End-to-End (E2E) en **Python + Selenium WebDriver + Pytest** aplicando el patrón **Page Object Model (POM)**, esperas explícitas (`WebDriverWait`), reportes HTML autocontenidos (`pytest-html`) y ejecución automática en **GitHub Actions**.

---

## 🎯 Cobertura de Pruebas

| ID | Escenario | Tipo | Validación Principal |
| :--- | :--- | :--- | :--- |
| **SD-01** | Login exitoso (`standard_user`) | Funcional / Smoke | Redirección al catálogo `Products` |
| **SD-02** | Usuario bloqueado (`locked_out_user`) | Negativo | Bloqueo de acceso y mensaje de error correspondiente |
| **SD-03** | Agregar producto al carrito | E2E | Actualización del contador del carrito (`1`) |

---

## 🗂️ Arquitectura del Proyecto (POM)

```text
saucedemo-selenium-python/
├── .github/workflows/
│   └── selenium.yml          # Pipeline CI/CD en GitHub Actions + reporte HTML
├── pages/
│   ├── login_page.py         # Page Object: pantalla de login y errores
│   └── inventory_page.py     # Page Object: catálogo y carrito
├── tests/
│   ├── conftest.py           # Fixture de Chrome Headless con Selenium Manager
│   └── test_saucedemo.py     # Suite Pytest (SD-01 a SD-03)
└── requirements.txt
```

---

## 🚀 Cómo ejecutar localmente

```bash
# 1. Clonar el repositorio
git clone https://github.com/PinoJoel/saucedemo-selenium-python.git
cd saucedemo-selenium-python

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar la suite y generar el reporte HTML
pytest -v --html=reports/selenium-report.html --self-contained-html
```

---

👨‍💻 **Autor:** [Joel Pino](https://www.linkedin.com/in/pinojoe/) — QA Automation Engineer & SDET
