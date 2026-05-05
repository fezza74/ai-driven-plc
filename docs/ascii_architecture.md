# ASCII Architecture Diagram

Below is a simplified ASCII diagram of the Virtual PLC architecture.

---

                +----------------------+
                |        Web HMI       |
                |  HTML / JS / CSS     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |        API           |
                |     FastAPI          |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |      Runtime         |
                |  Coils / Registers   |
                |  Scan Cycle Loop     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |      Executor        |
                |  Boolean / Math Ops  |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |       Parser         |
                |   ST-like Language   |
                +----------------------+

Optional:

                +----------------------+
                |    Modbus Server     |
                |   Coils / Registers  |
                +----------------------+
