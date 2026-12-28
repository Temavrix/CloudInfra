FROM public.ecr.aws/lambda/python:3.11

COPY requirements.txt ${LAMBDA_TASK_ROOT}/

RUN python -m pip install --upgrade pip && python -m pip install --no-cache-dir --index-url https://pypi.org/simple --only-binary=:all: -r requirements.txt

COPY lambda_function.py ${LAMBDA_TASK_ROOT}/
COPY email_priority_model.pkl ${LAMBDA_TASK_ROOT}/

CMD ["lambda_function.lambda_handler"]
