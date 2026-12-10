from pathlib import Path
from dotenv import load_dotenv
import uvicorn
ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')
uvicorn.run('app.main:app', host='0.0.0.0', port=8000, reload=True, app_dir=str(ROOT))
