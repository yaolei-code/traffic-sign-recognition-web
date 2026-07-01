# Cloud Deployment

This note records the current cloud deployment for the Streamlit traffic sign
recognition demo.

## Public URL

- App: http://168.144.141.97:9001
- Server path: `/opt/traffic-sign-recognition-web`
- Runtime: Python 3.12 virtual environment at `/opt/traffic-sign-recognition-web/.venv`
- Process manager: `systemd`
- Service name: `traffic-sign-recognition-web`
- Port: `9001`

## Current Deployed Scope

The deployed demo uses two trained GTSRB models:

- `cnn`: baseline CNN
- `mobilenet_v2`: lightweight improved model

ResNet18 implementation remains in the codebase for extension, but it is not
shown in the deployed model selector because no `models/resnet18.pth` weight is
included.

Required deployed files:

```text
app.py
configs/
src/
models/
assets/
outputs/
requirements.txt
```

Large local-only files are intentionally not deployed:

```text
.venv/
data/
.git/
backup_*/
teammate_package/
*.docx
```

## Maintenance Commands

```bash
ssh root@168.144.141.97

systemctl status traffic-sign-recognition-web
journalctl -u traffic-sign-recognition-web -f
systemctl restart traffic-sign-recognition-web
```

Quick HTTP check:

```bash
curl -I http://localhost:9001
curl -I http://168.144.141.97:9001
```

Quick model smoke test on the server:

```bash
cd /opt/traffic-sign-recognition-web
.venv/bin/python - <<'PY'
from PIL import Image
from src.predictor import TrafficSignPredictor
from src.models import available_models

print(available_models())
p = TrafficSignPredictor("mobilenet_v2", "models/mobilenet_v2.pth")
print(p.predict(Image.open("assets/samples/14.png"), top_k=1))
PY
```

Expected result includes `Stop` for sample `14.png`.

## Redeploy From Local Machine

From the local project root, prepare a small deployment package instead of
uploading the whole workspace:

```powershell
New-Item -ItemType Directory -Path deploy_staging -Force
Copy-Item app.py,requirements.txt -Destination deploy_staging
Copy-Item src,configs,models,assets,outputs -Destination deploy_staging -Recurse
Compress-Archive -Path deploy_staging\* -DestinationPath traffic-sign-recognition-web-deploy.zip -Force
scp traffic-sign-recognition-web-deploy.zip root@168.144.141.97:/opt/traffic-sign-recognition-web/deploy.zip
```

Then update the server:

```bash
ssh root@168.144.141.97
cd /opt/traffic-sign-recognition-web
python3 -m zipfile -e deploy.zip .
.venv/bin/pip install -r requirements.txt
systemctl restart traffic-sign-recognition-web
```

After redeploying, open http://168.144.141.97:9001 and test one built-in sample.
