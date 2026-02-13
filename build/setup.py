from setuptools import setup, find_namespace_packages

if __name__ == '__main__':
    setup(
        name='drivence_core',
        version='1.0.0',
        description='Drivence core modules',
        packages=find_namespace_packages(include=["core*"]),
        include_package_data=True,
        package_data={"": ["*.so", "*.pyd", "*.pyi"]},
        zip_safe=False,
    )
