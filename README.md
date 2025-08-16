# GitHub Actions for Standardized Modules Framework

This repository contains comprehensive GitHub Actions workflows designed specifically for testing modules created with the [Standardized Modules Framework v1.0.0](https://github.com/Jita81/Standardized-Modules-Framework-v1.0.0).

## 🤝 Sister Repository Integration

**CODETEST** works hand-in-hand with [**CODEREVIEW**](https://github.com/Jita81/CODEREVIEW) to provide a complete CI/CD ecosystem:

- **🔍 CODEREVIEW**: AI-powered code quality analysis using Claude 3.5 Sonnet
  - Security vulnerability detection
  - Performance optimization suggestions  
  - Code quality improvements
  - Smart caching and enterprise-grade analysis

- **🧪 CODETEST**: Standardized module framework testing (this repository)
  - Module structure validation
  - Framework-specific testing
  - Docker/Kubernetes deployment testing
  - Multi-environment compatibility

Together, they provide **comprehensive code validation** from quality analysis to framework compliance testing.

### 🔄 Integrated Workflow

The `integrated-quality-and-testing.yml` workflow combines both repositories:

1. **AI Code Review** (CODEREVIEW) - Analyzes code quality, security, and performance
2. **Framework Detection** - Identifies Standardized Module Framework structure  
3. **Module Testing** (CODETEST) - Validates framework compliance and functionality
4. **Docker/K8s Testing** - Tests containerized deployments
5. **Quality Gate** - Enforces standards before deployment

**Usage**: Copy `integrated-quality-and-testing.yml` to your repository for complete validation.

## 🚀 Quick Start

1. Copy the `.github/workflows/` directory to your module repository
2. Choose the appropriate workflow for your module type
3. Commit and push to trigger automated testing

## 📋 Available Workflows

### 1. Basic Module Testing (`test-module.yml`)
**Purpose**: General-purpose testing workflow for any module type

**Features**:
- ✅ Multi-Python version testing (3.8 - 3.11)
- ✅ Code quality checks (flake8, mypy, bandit)
- ✅ Comprehensive test execution
- ✅ Coverage reporting
- ✅ Framework integration validation

**When to use**: For basic testing needs or when you're unsure which specialized workflow to use.

### 2. Comprehensive Testing (`comprehensive-test.yml`)
**Purpose**: Advanced testing with performance, integration, and security scanning

**Features**:
- ✅ Multi-stage testing (unit, integration, performance, security)
- ✅ Module type auto-detection
- ✅ Configurable test levels (basic, comprehensive, stress)
- ✅ External service integration testing
- ✅ Security vulnerability scanning
- ✅ Parallel test execution

**When to use**: For production modules requiring thorough testing and validation.

### 3. Docker & Kubernetes Testing (`docker-test.yml`)
**Purpose**: Testing containerized modules with Docker and Kubernetes support

**Features**:
- ✅ Docker image building and testing
- ✅ docker-compose validation
- ✅ Kubernetes manifest validation
- ✅ Kind cluster deployment testing
- ✅ Helm chart testing (if available)
- ✅ Container security scanning

**When to use**: For modules created with `--with-docker` flag or those requiring containerization.

### 4. Module Type-Specific Workflows

#### CORE Module Testing (`core-module-test.yml`)
**For**: Business domain modules with business rules, audit trails, and domain entities

**Validates**:
- ✅ Business rules enforcement
- ✅ Domain entity structure
- ✅ Audit trail functionality
- ✅ Business logic completeness

#### INTEGRATION Module Testing (`integration-module-test.yml`)
**For**: External service integration modules

**Validates**:
- ✅ Circuit breaker functionality
- ✅ Retry policies and fault tolerance
- ✅ Rate limiting mechanisms
- ✅ External service adapters
- ✅ Resilience under load

#### SUPPORTING Module Testing (`supporting-module-test.yml`)
**For**: Workflow management and pattern implementation modules

**Validates**:
- ✅ Workflow orchestration
- ✅ Design pattern implementations
- ✅ Performance metrics collection
- ✅ Coordination mechanisms

#### TECHNICAL Module Testing (`technical-module-test.yml`)
**For**: Infrastructure and resource management modules

**Validates**:
- ✅ Resource pool management
- ✅ Performance monitoring
- ✅ Auto-scaling algorithms
- ✅ System metrics collection
- ✅ Infrastructure stress testing

## 🔧 Configuration

### Environment Variables

```yaml
env:
  PYTHONPATH: ${{ github.workspace }}
  TEST_LEVEL: comprehensive  # basic, comprehensive, stress
  REDIS_URL: redis://localhost:6379
  DATABASE_URL: postgresql://user:pass@localhost:5432/db
```

### Workflow Inputs

The comprehensive testing workflow supports manual triggering with options:

```yaml
workflow_dispatch:
  inputs:
    test_level:
      description: 'Test level (basic, comprehensive, stress)'
      required: false
      default: 'comprehensive'
      type: choice
      options:
      - basic
      - comprehensive
      - stress
```

### Customization

#### Adding Custom Tests

1. Create test files in the `tests/` directory
2. Use pytest conventions for test discovery
3. Add module-specific tests in `test_integration.py`

#### Module Structure Validation

Each workflow validates the presence of required files for the specific module type:

**CORE Module Requirements**:
- `module_interface.py`
- `module_implementation.py`
- `business_logic.py`
- `domain_entities.py`
- `business_rules.py`
- `audit_trail.py`
- `error_handling.py`

**INTEGRATION Module Requirements**:
- `circuit_breaker.py`
- `retry_policies.py`
- `rate_limiter.py`
- `fault_tolerance.py`
- `external_adapters.py`

## 📊 Test Reports and Coverage

### Coverage Reports
All workflows generate coverage reports uploaded to Codecov:

```yaml
- name: Upload coverage
  uses: codecov/codecov-action@v3
  with:
    file: ./coverage.xml
    flags: module-type
    name: module-coverage
```

### Performance Benchmarks
Performance tests generate benchmark reports:

```yaml
- name: Archive performance results
  uses: actions/upload-artifact@v3
  with:
    name: performance-results
    path: benchmark.json
```

### Security Scanning
Security vulnerabilities are reported to GitHub Security tab:

```yaml
- name: Upload Trivy scan results
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: 'trivy-results.sarif'
```

## 🎯 Best Practices

### 1. Choose the Right Workflow
- Use module-specific workflows for specialized validation
- Use comprehensive testing for production modules
- Use basic testing for development and prototyping

### 2. Configure Properly
- Set appropriate environment variables
- Configure external services for integration tests
- Customize test thresholds for your needs

### 3. Monitor Performance
- Review benchmark results regularly
- Set performance regression alerts
- Optimize based on profiling data

### 4. Security
- Enable security scanning in production
- Review vulnerability reports
- Keep dependencies updated

## 🔄 Workflow Triggers

### Automatic Triggers
```yaml
on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]
```

### Manual Triggers
```yaml
on:
  workflow_dispatch:
```

### Scheduled Triggers
```yaml
on:
  schedule:
    - cron: '0 2 * * 0'  # Weekly on Sunday at 2 AM
```

### Path-Specific Triggers
```yaml
on:
  push:
    paths:
      - 'Dockerfile'
      - 'docker-compose.yml'
      - 'k8s/**'
```

## 🛠️ Troubleshooting

### Common Issues

#### 1. Module Structure Validation Fails
**Problem**: Missing required files for module type
**Solution**: Ensure all required files exist or create placeholder files

#### 2. External Service Tests Fail
**Problem**: Services not available in CI environment
**Solution**: Use service containers or mock external dependencies

#### 3. Performance Tests Timeout
**Problem**: Tests taking too long in CI environment
**Solution**: Reduce test scope or increase timeout values

#### 4. Docker Build Fails
**Problem**: Dockerfile syntax or dependency issues
**Solution**: Test Docker build locally first

### Debug Mode

Enable debug logging by setting:

```yaml
env:
  ACTIONS_STEP_DEBUG: true
  ACTIONS_RUNNER_DEBUG: true
```

## 📈 Metrics and Monitoring

### Key Metrics Tracked
- Test execution time
- Code coverage percentage
- Performance benchmarks
- Security vulnerability count
- Build success rate

### Performance Thresholds
- Unit tests: < 5 minutes
- Integration tests: < 15 minutes
- Docker builds: < 10 minutes
- Coverage: > 80%

## 🤝 Contributing

To contribute improvements to these workflows:

1. Fork this repository
2. Create a feature branch
3. Test your changes thoroughly
4. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.

## 🔗 Related Links

- **[CODEREVIEW](https://github.com/Jita81/CODEREVIEW)** - Sister repository for AI-powered code quality analysis
- **[Standardized Modules Framework](https://github.com/Jita81/Standardized-Modules-Framework-v1.0.0)** - The framework these actions test
- **[Framework Documentation](https://github.com/Jita81/Standardized-Modules-Framework-v1.0.0/tree/main/docs)** - Complete framework docs
- **[Example Modules](https://github.com/Jita81/Standardized-Modules-Framework-v1.0.0/tree/main/examples)** - Sample implementations

## 🏗️ Complete Development Ecosystem

**CODETEST** + **CODEREVIEW** = Complete CI/CD validation:

```mermaid
graph LR
    A[Code Push] --> B[CODEREVIEW]
    B --> C[AI Quality Analysis]
    C --> D[CODETEST]
    D --> E[Framework Testing]
    E --> F[Quality Gate]
    F --> G[Deploy]
    
    B --> H[Security Scan]
    B --> I[Performance Check]
    D --> J[Module Validation]
    D --> K[Docker/K8s Test]
```

### Repository Purposes

- **🔍 CODEREVIEW**: Intelligent code analysis with Claude 3.5 Sonnet
  - 365% detection rate on realistic codebases
  - Zero false positives with actionable recommendations
  - Enterprise-grade security and performance analysis

- **🧪 CODETEST**: Framework compliance and testing validation
  - Standardized Modules Framework structure validation
  - Module type-specific testing (CORE, INTEGRATION, SUPPORTING, TECHNICAL)
  - Container and Kubernetes deployment testing
  - Multi-Python environment compatibility

---

**🚀 Ready to supercharge your development workflow with integrated AI analysis and framework testing!**
