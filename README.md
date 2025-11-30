# Volo Sports Drop-In Monitor

An AWS Lambda function that monitors Volo Sports for new men's soccer drop-in openings in San Diego and notifies you when spots become available.

## Features

- Scans Volo Sports for available drop-in soccer sessions
- Runs every 10 minutes using AWS EventBridge
- Logs availability to CloudWatch Logs
- Ready for deployment with AWS SAM

## Prerequisites

- Python 3.9+
- AWS CLI configured with appropriate permissions
- AWS SAM CLI

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/volo-poller.git
   cd volo-poller
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure**
   - Copy `.env.example` to `.env` and update with your settings
   - Update `template.yaml` if you need to change AWS settings

## Deployment

```bash
# Build and package the application
sam build

# Deploy to AWS
sam deploy --guided
```

## Environment Variables

- `TARGET_WEBSITE`: The Volo Sports URL to monitor (default: San Diego men's soccer)

## License

MIT
