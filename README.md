# AI Agent Deployer

Prosta aplikacja w Pythonie ułatwiająca uruchamianie i monitorowanie agentów AI w środowisku chmurowym.

## Wymagania
- Python 3.11+
- pakiet `pyyaml`

## Instalacja
1. (opcjonalnie) utwórz wirtualne środowisko.
2. Zainstaluj zależności:
   ```
   pip install pyyaml
   ```

## Konfiguracja agentów
Pliki konfiguracyjne znajdują się w katalogu `configs`. Każdy z nich opisuje jednego agenta w formacie YAML. Przykład pliku:

```yaml
name: example_agent
command: python example_agent.py
model_path: /path/to/model.pt
params:
  - --batch-size
  - "32"
resources:
  cpu: 2
  memory: 4g
```

- `name` – nazwa agenta (musi być unikalna).
- `command` – polecenie startowe.
- `model_path` – ścieżka do modelu.
- `params` – lista dodatkowych parametrów przekazywanych do polecenia.
- `resources` – opcjonalne informacje o wymaganych zasobach (np. CPU, pamięć).

## Użytkowanie

Dostępne polecenia:

```
python ai_deployer.py list
python ai_deployer.py start <nazwa>
python ai_deployer.py stop <nazwa>
python ai_deployer.py restart <nazwa>
python ai_deployer.py status <nazwa>
python ai_deployer.py logs <nazwa>
```

Logi z działania agentów trafiają do katalogu `logs`.

## Dodawanie nowych agentów

1. Utwórz nowy plik `*.yaml` w katalogu `configs` na podstawie przykładu.
2. Uruchom `python ai_deployer.py list`, aby upewnić się, że agent został wykryty.
3. Korzystaj z poleceń `start`, `stop` i `status` do zarządzania jego cyklem życia.

## Licencja
Projekt dostępny jest na licencji MIT.
