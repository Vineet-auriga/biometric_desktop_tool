# Biometric Desktop Integration Tool

A cross-platform desktop application for integrating biometric attendance devices with HRMS systems using Python and PostgreSQL.

## 🚀 Project Overview

This tool provides centralized biometric attendance tracking across multiple device manufacturers with local PostgreSQL storage and HRMS synchronization capabilities.

### Key Features
- **Cross-Platform**: Windows, macOS, and Linux support
- **Multi-Device Integration**: ZKTeco, Suprema, eSSL, Morpho, and more
- **Real-Time Processing**: Live attendance capture and validation
- **Offline-First**: Local PostgreSQL database with automatic sync
- **Simple UI**: Efficient Tkinter interface focused on functionality
- **Enterprise-Ready**: Connection pooling, error handling, and logging

## 🏗️ Architecture

- **Language**: Python 3.8+
- **UI Framework**: Tkinter (cross-platform native)
- **Database**: PostgreSQL (enterprise-grade)
- **Communication**: TCP/IP, HTTP/HTTPS, Serial (RS232/RS485), USB
- **Packaging**: PyInstaller (single executable)

## 📁 Project Structure

```
src/
├── main.py                 # Application entry point
├── core/                   # Core application logic
├── controllers/            # UI controllers
├── services/              # Business logic services
├── models/                # Data models (SQLAlchemy)
├── database/              # Database layer
├── integrations/          # Device adapters
├── ui/                    # User interface components
├── utils/                 # Utility functions
└── tests/                 # Test suite

config/                    # Configuration files
docs/                      # Documentation
logs/                      # Application logs
requirements.txt           # Python dependencies
```

## 🛠️ Development Setup

### Prerequisites
- Python 3.8 or higher
- PostgreSQL 12+ server
- Git

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/Vineet-auriga/biometric_desktop_tool.git
   cd biometric_desktop_tool
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. **Run the application**
   ```bash
   python src/main.py
   ```

### System Dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk libpq-dev
```

**CentOS/RHEL:**
```bash
sudo yum install tkinter postgresql-devel
```

**Windows:**
- Tkinter included with Python
- PostgreSQL client libraries included with psycopg2-binary

## 📋 Development Progress

- ✅ **Week 1**: Project foundation and database infrastructure
- ⏳ **Week 2**: UI framework and device integration
- ⏳ **Week 3**: Multi-device support and protocols
- ⏳ **Week 4**: Real-time processing and MVP
- ⏳ **Week 5**: HRMS integration and synchronization
- ⏳ **Week 6**: Administrative features
- ⏳ **Week 7**: Cross-platform testing and security
- ⏳ **Week 8**: Deployment packaging

## 📚 Documentation

- **[Business Requirements Document (BRD)](BRD.md)** - Project scope and objectives
- **[Functional Requirements Document (FRD)](FRD.md)** - Detailed functional specifications
- **[Technical Requirements Document (TRD)](TRD.md)** - Technical implementation details
- **[Development Setup Guide](DEVELOPMENT_SETUP.md)** - Environment setup instructions
- **[Best Practices Guide](Development_Best_Practices.md)** - Development guidelines
- **[Implementation Plan](8_Week_Implementation_Plan.md)** - 8-week development timeline
- **[Task Progress Tracker](Task_Progress_Tracker.md)** - Real-time progress monitoring

## 🧪 Testing

```bash
# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Code quality checks
flake8 src/
mypy src/
black src/ --check
```

## 📦 Building

### Development Build
```bash
python src/main.py
```

### Production Build
```bash
# Create executable
pyinstaller --onefile --windowed src/main.py

# Platform-specific packaging
python build/build_config.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Workflow
- **master**: Production-ready code
- **development**: Integration branch for features
- **feature/**: Individual feature branches

## 🔧 Configuration

### Database Configuration
```json
{
  "database": {
    "host": "localhost",
    "port": 5432,
    "database": "biometric_integration",
    "user": "postgres",
    "password": "your_password",
    "pool_size": 10
  }
}
```

### Device Configuration
The application supports various biometric devices through adapter patterns:
- ZKTeco devices (TCP/IP and Serial)
- HTTP/HTTPS API devices
- Serial communication devices (RS232/RS485)
- USB-connected devices

## 🚨 Troubleshooting

### Common Issues

**"No module named 'tkinter'"**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# CentOS/RHEL
sudo yum install tkinter
```

**Database Connection Issues**
- Verify PostgreSQL server is running
- Check connection parameters in configuration
- Ensure user has proper database permissions

**Device Connection Failed**
- Verify device IP address and port
- Check network connectivity
- Ensure device is powered on and accessible

## 📄 License

This project is proprietary software. All rights reserved.

## 👥 Authors

- **Development Team** - *Initial work* - [Vineet-auriga](https://github.com/Vineet-auriga)

## 🙏 Acknowledgments

- Built with guidance from project requirements and specifications
- Uses open-source libraries and frameworks
- Follows industry best practices for desktop application development

---

**Status**: Active Development  
**Version**: 1.0.0-dev  
**Last Updated**: September 2025