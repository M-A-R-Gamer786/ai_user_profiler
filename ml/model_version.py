import pickle
import os
import shutil
import config

def save_model_version(model, folder=None):
    folder = folder or config.USER_FOLDER
    versions_folder = os.path.join(folder, "versions")
    os.makedirs(versions_folder, exist_ok=True)

    version = len(os.listdir(versions_folder)) + 1
    version_path = os.path.join(versions_folder, f"profile_v{version}.pkl")
    model.save(version_path)
    latest_path = os.path.join(folder, "profile.pkl")
    shutil.copy(version_path, latest_path)
    print(f"Saved version {version} -> {latest_path}")
    return version_path

def rollback(folder=None, version=None):
    folder = folder or config.USER_FOLDER
    versions_folder = os.path.join(folder, "versions")
    if version is None:
        # rollback to last version
        version_files = sorted(os.listdir(versions_folder))
        version = version_files[-1] if version_files else None
    if version:
        path = os.path.join(versions_folder, version)
        latest_path = os.path.join(folder, "profile.pkl")
        shutil.copy(path, latest_path)
        print(f"Rolled back to {version}")
        return latest_path
    print("No version found to rollback")
    return None
