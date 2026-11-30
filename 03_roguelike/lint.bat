@setlocal
call flake8 src test
set PYTHONPATH=. 
call pylint src test
@endlocal
