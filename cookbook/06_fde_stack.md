# FDE 스택 (Phase 2)

| 주제 | 도구 | 자료 |
|---|---|---|
| 코드 품질 | ruff, pytest | ruff: https://docs.astral.sh/ruff/ · pytest: https://docs.pytest.org/en/stable/ |
| CI | GitHub Actions | Building and testing Python — https://docs.github.com/en/actions/tutorials/build-and-test-code/python |
| 스케줄링(맥) | launchd | `man 5 launchd.plist` (로컬 매뉴얼) · Apple, Creating Launch Daemons and Agents — https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html (Documentation Archive, 2016 갱신분) |
| DB | PostgreSQL, TimescaleDB | PostgreSQL: https://www.postgresql.org/docs/current/ · TimescaleDB `time_bucket()`: https://www.tigerdata.com/docs/api/latest/hyperfunctions/time_bucket · `create_hypertable()`: https://www.tigerdata.com/docs/reference/timescaledb/hypertables/create_hypertable |
| ORM | SQLAlchemy 2.x | Unified Tutorial — https://docs.sqlalchemy.org/en/20/tutorial/ |
| API | FastAPI, pydantic v2 | FastAPI: https://fastapi.tiangolo.com/ · Pydantic: https://pydantic.dev/docs/validation/latest/get-started/ |
| 컨테이너 | Docker, Docker Compose | https://docs.docker.com/compose/ |
| OPC UA | asyncua (FreeOpcUa) | https://github.com/FreeOpcUa/opcua-asyncio · 예제: https://github.com/FreeOpcUa/opcua-asyncio/tree/master/examples (`server-minimal.py`, `client-minimal.py`) |
| MQTT | paho-mqtt, Mosquitto | paho-mqtt: https://eclipse.dev/paho/files/paho.mqtt.python/html/ · Mosquitto: https://mosquitto.org/documentation/ |
| 로컬 LLM | Ollama | https://docs.ollama.com/ |

## 확인 메모 (2026-11-24)

- 모든 URL은 이날 접속해 확인했다.
- TimescaleDB 문서는 docs.timescale.com 에서 tigerdata.com 으로 옮겨졌다 (회사명 변경, 옛 주소는 리다이렉트된다).
- `create_hypertable()` 은 레퍼런스 페이지에 legacy 로 표시돼 있고, 새 hypertable 은 `CREATE TABLE` 문법이 권장된다. Phase 2 week2 시작 때 다시 확인한다.
- SQLAlchemy 위 주소는 2.0 문서다. 사이트 기준 최신은 2.1 이므로 설치 버전에 맞는 문서를 본다.
- Pydantic 문서는 docs.pydantic.dev 에서 pydantic.dev/docs 로 옮겨졌다 (확인 당시 v2.14).
- paho-mqtt 위 주소는 2.x 문서다. 1.x 와 콜백 시그니처가 다르니 설치 버전을 확인한다.
- launchd 의 Apple 문서는 아카이브 문서라 내용이 오래됐다. 키 이름과 동작은 로컬 `man 5 launchd.plist` 를 기준으로 삼는다.
