# MainfrAI Modernizer

MainfrAI Modernizer is a neuro-san-studio hackathon extension for COBOL/JCL mainframe modernization analysis targeting Financial Services, Insurance, and Healthcare.

## Setup

1. Clone the repository and switch to the hackathon branch:

```powershell
git clone https://github.com/cognizant-ai-lab/neuro-san-studio.git
cd neuro-san-studio
git checkout hackathon
```

2. Create and activate a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Install the required packages:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. Set your Anthropic API key:

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
```

## Run MainfrAI Modernizer

From the repository root, start the neuro-san server:

```powershell
python -m neuro_san_studio run
```

When prompted, select the `mainfrai_modernizer` network and paste your COBOL source.

## Sample Input

Use the sample COBOL program at `samples/sample_payroll.cob` to demo the network.

## Notes

- The network is registered in `registries/mainfrai_modernizer.hocon`.
- The network is discoverable via `registries/manifest.hocon`.
- The code is grounded with two Python coded tools:
  - `coded_tools/mainfrai_modernizer/cobol_metrics.py`
  - `coded_tools/mainfrai_modernizer/knowledge_base.py`
