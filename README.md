# DDoS Attack Demonstration

⚠️ **EDUCATIONAL PURPOSE ONLY** ⚠️

This project demonstrates Distributed Denial of Service (DDoS) attacks in a controlled environment for educational and testing purposes. **Only use this against systems you own or have explicit permission to test.**

## 🎯 Project Overview

This demonstration includes:
- **Attack Script** (`main.py`) - A configurable DDoS simulator
- **Vulnerable Server** (`vulnerable_server.py`) - An intentionally vulnerable HTTP server
- **Docker Setup** - Containerized target server for safe testing
- **Monitoring** (`monitor.py`) - Real-time attack monitoring

## 📋 Prerequisites

- Python 3.8+ 
- Docker and Docker Compose
- Basic understanding of networking concepts

## 🚀 Quick Start

### Option 1: Docker Setup (Recommended)

1. **Start the vulnerable server:**
   ```bash
   docker-compose up vulnerable-server
   ```

2. **In another terminal, run the attack:**
   ```bash
   python main.py --target localhost --port 8080 --threads 500
   ```

3. **Monitor the attack (optional):**
   ```bash
   # In a third terminal
   docker-compose --profile monitoring up
   ```

### Option 2: Local Python Setup

1. **Start the vulnerable server locally:**
   ```bash
   python vulnerable_server.py --port 8080
   ```

2. **Run the attack:**
   ```bash
   python main.py --target localhost --port 8080 --threads 500
   ```

## 📊 Monitoring the Attack

### Web Interface
- **Server Status**: http://localhost:8080 (auto-refreshes during attack)
- **JSON Stats**: http://localhost:8080/stats
- **Slow Endpoint**: http://localhost:8080/slow

### Real-time Monitoring
```bash
python monitor.py --target http://localhost:8080
```

## ⚙️ Configuration Options

### Attack Script (`main.py`)

```bash
python main.py [OPTIONS]

Options:
  --target HOST     Target hostname/IP (default: localhost)
  --port PORT       Target port (default: 8080)
  --threads NUM     Concurrent threads (default: 1000)
  --delay SECONDS   Delay between requests (default: 0.001)
  --help           Show help message
```

**Examples:**
```bash
# Light attack
python main.py --threads 100 --delay 0.01

# Heavy attack
python main.py --threads 2000 --delay 0.001

# Attack remote target
python main.py --target 192.168.1.100 --port 80 --threads 500
```

### Vulnerable Server (`vulnerable_server.py`)

```bash
python vulnerable_server.py [OPTIONS]

Options:
  --host HOST       Host to bind (default: 0.0.0.0)
  --port PORT       Port to bind (default: 8080)
  --help           Show help message
```

## 🐳 Docker Commands

### Basic Operations
```bash
# Start vulnerable server
docker-compose up vulnerable-server

# Start with monitoring
docker-compose --profile monitoring up

# Build and start in background
docker-compose up -d

# Stop all services
docker-compose down

# Remove everything
docker-compose down --volumes --remove-orphans
```

### Advanced Docker Usage
```bash
# Scale servers (for testing load balancing)
docker-compose up --scale vulnerable-server=2

# View logs
docker-compose logs -f vulnerable-server

# Execute commands in container
docker-compose exec vulnerable-server bash
```

## 📈 Understanding the Attack

### What You'll Observe

1. **Connection Exhaustion**: Server struggles with many simultaneous connections
2. **Resource Depletion**: CPU and memory usage spike
3. **Response Degradation**: Web interface becomes slow/unresponsive
4. **Service Denial**: Server may stop responding entirely

### Key Metrics

- **Total Requests**: Cumulative HTTP requests sent
- **Active Connections**: Current simultaneous connections
- **Success Rate**: Percentage of successful connections
- **Requests Per Second (RPS)**: Attack intensity

### Attack Phases

1. **Ramp-up**: Connections increase gradually
2. **Saturation**: Server resources become exhausted
3. **Degradation**: Response times increase dramatically
4. **Denial**: Server stops responding to legitimate requests

## 🛡️ Mitigation Techniques Demonstrated

The vulnerable server intentionally lacks these protections:

- **Rate Limiting**: No request rate controls
- **Connection Limits**: Unlimited simultaneous connections
- **Request Timeouts**: No automatic connection cleanup
- **Load Balancing**: Single point of failure
- **DDoS Protection**: No traffic filtering

## 🔧 Troubleshooting

### Common Issues

**"Address already in use"**
```bash
# Find process using port 8080
lsof -i :8080
# Kill the process
kill -9 <PID>
```

**Docker issues**
```bash
# Reset Docker environment
docker-compose down --volumes
docker system prune -f
```

**High system load**
```bash
# Reduce attack intensity
python main.py --threads 50 --delay 0.1
```

## 📚 Educational Objectives

### Learn About:
- How DDoS attacks work
- Server resource limitations
- Network connection handling
- Attack detection and monitoring
- Defense strategy planning

### Don't Use For:
- Attacking systems you don't own
- Malicious activities
- Production system testing without approval
- Illegal activities

## ⚖️ Legal and Ethical Considerations

### ✅ Appropriate Use:
- Testing your own servers
- Educational demonstrations
- Authorized penetration testing
- Security research with permission

### ❌ Inappropriate Use:
- Attacking third-party systems
- Disrupting online services
- Causing financial damage
- Any illegal activities

**Remember**: Unauthorized DDoS attacks are illegal in most jurisdictions and can result in serious legal consequences.

## 🛠️ Technical Details

### Attack Methodology
- **TCP Connection Flood**: Opens many simultaneous connections
- **HTTP Request Spam**: Sends continuous HTTP requests
- **Resource Exhaustion**: Consumes server memory and CPU
- **Connection Keep-Alive**: Maintains connections to exhaust limits

### Server Vulnerabilities
- **No Connection Pooling**: Creates new thread per connection
- **No Rate Limiting**: Accepts unlimited requests per IP
- **Slow Endpoints**: Deliberate processing delays
- **No Request Filtering**: Accepts all incoming connections

## 📄 File Structure

```
DDOS_DEMO/
├── main.py              # DDoS attack simulator
├── vulnerable_server.py # Vulnerable HTTP server
├── monitor.py           # Attack monitoring script
├── Dockerfile           # Container definition
├── docker-compose.yml   # Multi-container setup
├── pyproject.toml       # Python dependencies
├── README.md            # This documentation
└── uv.lock             # Dependency lock file
```

## 🤝 Contributing

This is an educational project. If you have suggestions for improvements or additional educational features, please feel free to contribute.

## 📞 Support

If you encounter issues or have questions about the educational aspects of this demonstration, please check the troubleshooting section or review the code comments for guidance.

---

**Disclaimer**: This software is provided for educational purposes only. The authors are not responsible for any misuse or damage caused by this software. Always ensure you have proper authorization before testing security tools.
