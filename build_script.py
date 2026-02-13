import os
import shutil
import time

if __name__ == '__main__':
    print("*" * 10, "Step 1", "*" * 10)
    time.sleep(2)
    os.system("cd build && python setup.py bdist_wheel")

    print("*" * 10, "Step 2", "*" * 10)
    time.sleep(2)
    os.system("cd build && pip install dist/drivence_core-1.0.0-py3-none-any.whl")

    shutil.rmtree("./build/build")
    shutil.rmtree("./build/dist")
    shutil.rmtree("./build/drivence_core.egg-info")
    print("Done.")
