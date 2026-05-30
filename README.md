# LiteBank Async Test

Proyecto de automatización desarrollado para validar el flujo de registro asíncrono de usuarios en Lite Bank.

## Tecnologías utilizadas

- Python
- Playwright
- Pytest
- Page Object Model (POM)
- Docker
- Apache Kafka
- GitHub Actions

## Ejecución local

```bash
pip install -r requirements.txt
playwright install
pytest -v
pytest -v --count=3
