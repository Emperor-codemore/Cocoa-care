"""
app/
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── farm.py
│   ├── diagnosis.py
│   ├── ai.py
│   ├── advisory.py
│   ├── notification.py
│   └── audit.py
├── extensions.py
├── app.py
```
"""

# Each file contains **logically related tables only**.


### 3.1 `models/user.py`
from app.extensions import db

class Role(db.Model):
    __tablename__ = 'roles'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True)

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'))
    full_name = db.Column(db.String(150))
    email = db.Column(db.String(150), unique=True)
    phone = db.Column(db.String(20))
    password_hash = db.Column(db.String(255))
    oauth_provider = db.Column(db.String(20))
    preferred_language = db.Column(db.String(50))
    notification_preference = db.Column(db.String(20))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime)

### 3.2 `models/farm.py`
from app.extensions import db

class Farm(db.Model):
    __tablename__ = 'farms'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    farm_name = db.Column(db.String(150))
    location = db.Column(db.String(150))
    size_hectares = db.Column(db.Numeric(6,2))
    latitude = db.Column(db.Numeric(10,8))
    longitude = db.Column(db.Numeric(11,8))

class CocoaTree(db.Model):
    __tablename__ = 'cocoa_trees'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'))
    tree_code = db.Column(db.String(50))
    age_years = db.Column(db.Integer)

### 3.3 `models/diagnosis.py`
from app.extensions import db

class Diagnosis(db.Model):
    __tablename__ = 'diagnoses'
    id = db.Column(db.Integer, primary_key=True)
    farm_id = db.Column(db.Integer, db.ForeignKey('farms.id'))
    image_path = db.Column(db.String(255))
    diagnosis_type = db.Column(db.String(50))
    confidence_score = db.Column(db.Numeric(5,2))
    status = db.Column(db.String(20))


### 3.4 `models/ai.py`
from app.extensions import db

class InferenceResult(db.Model):
    __tablename__ = 'inference_results'
    id = db.Column(db.Integer, primary_key=True)
    diagnosis_id = db.Column(db.Integer, db.ForeignKey('diagnoses.id'))
    predicted_class = db.Column(db.String(100))
    probability = db.Column(db.Numeric(6,4))
    model_name = db.Column(db.String(100))
    model_version = db.Column(db.String(20))

### 3.5 `models/advisory.py`

from app.extensions import db

class Recommendation(db.Model):
    __tablename__ = 'recommendations'
    id = db.Column(db.Integer, primary_key=True)
    diagnosis_id = db.Column(db.Integer, db.ForeignKey('diagnoses.id'))
    recommendation_text = db.Column(db.Text)
    language = db.Column(db.String(50))

### 3.6 `models/notification.py`
from app.extensions import db

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    title = db.Column(db.String(150))
    message = db.Column(db.Text)

### 3.7 `models/audit.py`
from app.extensions import db

class ActivityLog(db.Model):
    __tablename__ = 'activity_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    action = db.Column(db.String(150))
    ip_address = db.Column(db.String(45))


## 4. `models/__init__.py` (Critical)
from .user import User, Role
from .farm import Farm, CocoaTree
from .diagnosis import Diagnosis
from .ai import InferenceResult
from .advisory import Recommendation
from .notification import Notification
from .audit import ActivityLog
