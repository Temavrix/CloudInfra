# Repository for storing code infrastructure used in GCP, Azure and AWS by our services. 


Please consider donating some money to our organization to help fund this project:  
<a href="https://buymeacoffee.com/mahadhevha" target="_blank">
    <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" height="30"/>
</a>


## Table Of Contents
- [Architecture Overview](#architecture-overview)
- [Azure Development and Deployment Guide](#azure-development-and-deployment-guide)
  * [JAVA](#create-azure-function-project-java)
  * [Python](#create-azure-function-project-python)
  * [CosmosDB](#create-azure-cosmos-db)
- [AWS Development and Deployment Guide](#aws-development-and-deployment-guide)


## Architecture Overview

[![](https://mermaid.ink/img/pako:eNqdVm2PokgQ_iuV3mRyl6gRX3DkwyWo6JDoDBHMZFcukxYa5QZp0-DuOpv975fuBgTBzd7Nl9F6earq6ae6_YE86hOkoSCi37wDZik4E5e5MSTn3Z7h0wGs-dZFFk69wzyi36ANa4K9FPTTKQo9nIY0dtHfIgUA_JARj9tymOzPmr_pllUB2pilvCzGtO2NYW9dtEkIAzNJziSpR9mO7mxE1MnHKZFxYKc4PTdEPxn60nnipRn9h3gpPBEcpQfQYxxdkrAhw9osbWProldC3qML5HnWOUpIEU1iv8rTarJ10QqHUTKh3_8nTatJRlOBU2NpNXnb2MY658hiNAgjUg8yVrq53LpoGuEkCYOQ-GAcOer9CeZ8gnnIyA4nBGzCvoZehf9fnK7IvR5ujlLva16h6U7cfPKmb8ShFe3o5_RA4vSWy9oQiynnb0HpPiIwjejZByvCaUDZ8fcmmb6sjcosU8oItME-sTDew4TS9KZbx1jpWxc55IijMD1AG4zvJ0aSBCbYe-cdVuMX2dEs-HmAbpn3p9G_vM10h6PPcIoBxz5MsXe45Wv6Yq9e7O0fLprS5EgTmE14x2IjwGE4TkIx7FOYpJRdXPRnJX1tzEyRvSZ-mEAb1PYMX8BxltfIptbmm-epY748813UP86MwPwcS1r106m2WabtvKw_l7nVTWiDlTdVidaf9eXnL0YtWqztB9Fv92JpLPQpB38-fw1jqXUoxM-gDTPDWhtT3TFmv-KbqzP0GE1okIIY6jdkkx3Tjamg516xV0HcEX_QGF7J7r-snG6Zi1eebZmwwCn5hmsEygVa4uPOx9AGyUtlnygLPwi71dJSt21zboo75iZ7VSW1oeLbVJ8-GVKJcUy8dDaRioU29O6rqngioN3-6_oSwIO8W0oxmSMLk0-BDJMXvfwsrvA8S96qIiW7PeGhuCLlx_kEHsQelyrNJ9VmSq6sbObmN0bJyb8Kl9xKeMi1nE_D_8tdkBbdskrp2RgN2DlMc1kxcpMva0N4ZNkiK-uCu8QdIPspJ0tuStTlDk6WsC8yFoUiS8TmgdLPI8v8ymhu5aq5IV-Ycp9UVNXVyTS1CpMEOpzqQrTF1IVFIvF6ZRAJW_flYulcV8WcgUPfSSwqVYKzd4pHmz5_ndILfCUsDLJnSmRIxBs6OrAke-xdIIxTsmfXaHmP8ehitaRENE0LGI3T0spctXnHKXV6xymFdscp1NTkk9Pc8XCB3HEJTdwpNp9omubjFIufAqWkZkfGepMrU6-mabvs6c09XF8N5kXW1q1dLk1TCbEojbXlNmma5vGfHYU9W9uaXZ40RyInRjycklIOV1kdSU5dNV6F3hgvdd7Qr8ev8RkJID8RCMIo0j75O4ID0kpSRt-J9qk3VPtk1_JoRJn2SSF9_IhrEBl7GQLxybiEMPL6mPg5wsBT_PGwhpB3lzehBJgMC4jucKyq4xyiqw5If1eDELNn-QEJ-t6oyPfHo1FXzfNHj_1hN6i3UBxDAUJ6pHcF8XpqrwAZj5WdssucbR8nB8wYvmhDGKIW2rPQR1rKzqSFjoQdMf-KfvCKLkoP5EhcpIGLfMzeXeTGP1ELnXD8hdJjnsboeX9AWoCjhAgn0n6g70hTe51uX-kqo1F_MOipyqiFLkhr9xSlM1LUwaOi9NSB0nv82UIfAq7bGQ_GPVVVVHUwGA4VdfjzXzjuOMU?type=png)](https://mermaid.live/edit#pako:eNqdVm2PokgQ_iuV3mRyl6gRX3DkwyWo6JDoDBHMZFcukxYa5QZp0-DuOpv975fuBgTBzd7Nl9F6earq6ae6_YE86hOkoSCi37wDZik4E5e5MSTn3Z7h0wGs-dZFFk69wzyi36ANa4K9FPTTKQo9nIY0dtHfIgUA_JARj9tymOzPmr_pllUB2pilvCzGtO2NYW9dtEkIAzNJziSpR9mO7mxE1MnHKZFxYKc4PTdEPxn60nnipRn9h3gpPBEcpQfQYxxdkrAhw9osbWProldC3qML5HnWOUpIEU1iv8rTarJ10QqHUTKh3_8nTatJRlOBU2NpNXnb2MY658hiNAgjUg8yVrq53LpoGuEkCYOQ-GAcOer9CeZ8gnnIyA4nBGzCvoZehf9fnK7IvR5ujlLva16h6U7cfPKmb8ShFe3o5_RA4vSWy9oQiynnb0HpPiIwjejZByvCaUDZ8fcmmb6sjcosU8oItME-sTDew4TS9KZbx1jpWxc55IijMD1AG4zvJ0aSBCbYe-cdVuMX2dEs-HmAbpn3p9G_vM10h6PPcIoBxz5MsXe45Wv6Yq9e7O0fLprS5EgTmE14x2IjwGE4TkIx7FOYpJRdXPRnJX1tzEyRvSZ-mEAb1PYMX8BxltfIptbmm-epY748813UP86MwPwcS1r106m2WabtvKw_l7nVTWiDlTdVidaf9eXnL0YtWqztB9Fv92JpLPQpB38-fw1jqXUoxM-gDTPDWhtT3TFmv-KbqzP0GE1okIIY6jdkkx3Tjamg516xV0HcEX_QGF7J7r-snG6Zi1eebZmwwCn5hmsEygVa4uPOx9AGyUtlnygLPwi71dJSt21zboo75iZ7VSW1oeLbVJ8-GVKJcUy8dDaRioU29O6rqngioN3-6_oSwIO8W0oxmSMLk0-BDJMXvfwsrvA8S96qIiW7PeGhuCLlx_kEHsQelyrNJ9VmSq6sbObmN0bJyb8Kl9xKeMi1nE_D_8tdkBbdskrp2RgN2DlMc1kxcpMva0N4ZNkiK-uCu8QdIPspJ0tuStTlDk6WsC8yFoUiS8TmgdLPI8v8ymhu5aq5IV-Ycp9UVNXVyTS1CpMEOpzqQrTF1IVFIvF6ZRAJW_flYulcV8WcgUPfSSwqVYKzd4pHmz5_ndILfCUsDLJnSmRIxBs6OrAke-xdIIxTsmfXaHmP8ehitaRENE0LGI3T0spctXnHKXV6xymFdscp1NTkk9Pc8XCB3HEJTdwpNp9omubjFIufAqWkZkfGepMrU6-mabvs6c09XF8N5kXW1q1dLk1TCbEojbXlNmma5vGfHYU9W9uaXZ40RyInRjycklIOV1kdSU5dNV6F3hgvdd7Qr8ev8RkJID8RCMIo0j75O4ID0kpSRt-J9qk3VPtk1_JoRJn2SSF9_IhrEBl7GQLxybiEMPL6mPg5wsBT_PGwhpB3lzehBJgMC4jucKyq4xyiqw5If1eDELNn-QEJ-t6oyPfHo1FXzfNHj_1hN6i3UBxDAUJ6pHcF8XpqrwAZj5WdssucbR8nB8wYvmhDGKIW2rPQR1rKzqSFjoQdMf-KfvCKLkoP5EhcpIGLfMzeXeTGP1ELnXD8hdJjnsboeX9AWoCjhAgn0n6g70hTe51uX-kqo1F_MOipyqiFLkhr9xSlM1LUwaOi9NSB0nv82UIfAq7bGQ_GPVVVVHUwGA4VdfjzXzjuOMU)

#### For Infrastructure in this repo:
* To build `PatchflowAI-analyzeAI` and `PatchflowAI-Pistory` head to: [Here](#create-azure-function-project-java)
* To build `CosmosDB` in AWS head to: [Here](#create-azure-cosmos-db)
* To build DEPRECATED `Nuvin Email Classifier` head to: [Here](#create-azure-function-project-python)
* To build `Lambda - Nuvin Firebase Authorizer` and `Lambda - Nuvin Mail Classifier` head to: [Here](#aws-development-and-deployment-guide)
* To build `API Gateway` in AWS head to: [Here](#create-the-api-gateway-http-api)
* To build `ConnectDB` in AWS head to: [Here](#create-the-dynamodb-table)

#### For Infrastructure not in this repo:
* To build `PatchFLow - React Application` head to: [Github](https://github.com/Temavrix/PatchFlow)
* To build `MailsBox - React Application` head to: [Github](https://github.com/Temavrix/MailsBox)
* To build `Temalith - Express Backend` stored in GCP head to: [Github](https://github.com/Temavrix/Temalith)
-----
-----

## Azure Development and Deployment Guide

### Create Azure Function project (JAVA)
These steps are only applicable to the folders of `PatchflowAI-analyzeAI` and `PatchflowAI-Pistory`.

#### Verify installations:
```
java -version
javac -version
mvn -version
node -version
npm -version
func --version
```
Verify Java environment variable:
```
echo $env:JAVA_HOME
```

#### Install Azure Functions Core Tools
```
>>> func --version
If missing:
>>> npm install -g azure-functions-core-tools@4 --unsafe-perm true
```

Terminal:
```bash
>>> mvn archetype:generate -DarchetypeGroupId=com.microsoft.azure -DarchetypeArtifactId=azure-functions-archetype -DarchetypeVersion=1.38 -DgroupId=com.patchflow -DartifactId=projectanalyzer-function -DinteractiveMode=false

OR

mvn archetype:generate ^
-DarchetypeGroupId=com.microsoft.azure ^
-DarchetypeArtifactId=azure-functions-archetype ^
-DarchetypeVersion=1.38 ^
-DgroupId=com.patchflow ^
-DartifactId=patchflowai-pistory ^
-DinteractiveMode=false
```
OR  
In VS Code (Recommended):  
1. Install extension: Azure Functions
2. Press: Ctrl + Shift + P
3. Search: Azure Functions: Create New Project
4. Select folder
5. Choose: Java and Java 17 and Choose: HTTP trigger
6. Enter Function name
7. Authorization: Function

Template:
```
PatchFlowAI-analyzeAI

mvn archetype:generate `
-DarchetypeGroupId=com.microsoft.azure `
-DarchetypeArtifactId=azure-functions-archetype `
-DarchetypeVersion=1.38 `
-DjavaVersion=17 `
-DgroupId=com.patchflow `
-DartifactId=patchflowai-analyzeai `
-DinteractiveMode=false

PatchFlow-Pistory

mvn archetype:generate `
-DarchetypeGroupId=com.microsoft.azure `
-DarchetypeArtifactId=azure-functions-archetype `
-DarchetypeVersion=1.38 `
-DjavaVersion=17 `
-DgroupId=com.patchflow `
-DartifactId=patchflowai-pistory `
-DinteractiveMode=false
```

#### Test locally
Navigate to the project directory:
```
cd path-to-function-project
```
Build:
```
mvn clean package -DskipTests
```
Run locally:
```
mvn azure-functions:run
```
The local HTTP endpoint is generally:
```
http://localhost:7071/api/FunctionName
```
Use -DskipTests only when intentionally skipping automated tests. For a complete validation:
```
mvn clean package
```

#### Deploy this Function App to Azure
Check the pom.xml configuration:
* functionAppName must match the existing Azure Function App name.
* Java version must match the deployed runtime.
* Azure Functions runtime should be version 4.

Build and deploy:
```
mvn clean package azure-functions:deploy
```
Alternatively:
```
mvn azure-functions:deploy
```

#### Connect Azure Function Apps to Java App
Store credentials in `application.yml` or environment variables. In our live application it is stored in `core/patchflow` in [Patchflow](https://github.com/Temavrix/PatchFlow):
```
spring:
  application:
    name: patchflow
azure:
    function:
      url: ${AZURE_FUNCTION_URL:YOUR_AZURE_FUNCTION_URL}
      pulse:
        url: ${AZURE_PULSE_FUNCTION_URL:YOUR_AZURE_PULSE_FUNCTION_URL}
```

-----

### Create Azure Function project (PYTHON)
These steps are only applicable to the folder of `NuvinEmailClassifier`. 
Note: This project is DEPRECATED.

#### Verify installations:
```
python --version
py --version
func --version
az version
```

#### Install Azure CLI 
Install Azure CLI on Windows, restart PowerShell and test the workspace: 
```
winget install --exact --id Microsoft.AzureCLI
```
Restart PowerShell and Verify installation:
```
Test-Path "C:\Program Files\Microsoft SDKs\Azure\CLI2\wbin\az.cmd"

& "C:\Program Files\Microsoft SDKs\Azure\CLI2\wbin\az.cmd" version

az version
```

#### Add Azure CLI to PATH:
```
$env:Path += ";C:\Program Files\Microsoft SDKs\Azure\CLI2\wbin"
```

Login to Azure and check subscription:
```
az login

OR

az login --tenant YOUR_TENANT --use-device-code
```

Select the required subscription if necessary:
```
az account show

az account list --output table

az account set --subscription YOUR_SUBSCRIPTION_ID
```

#### Test locally
```
func start
```

#### Deploy this function to Azure
From the project root directory:
```
func azure functionapp publish NuvinEmailClassifier
```
For Linux deployments where a remote build is needed, use:
```
func azure functionapp publish NuvinEmailClassifier --build remote
```

#### Connect Azure Function Apps to Python App
Store credentials in `.env`. In our live application it was stored in `.env` in [Temalith](https://github.com/Temavrix/Temalith) before being DEPRECATION:
```
AZURE_FUNCTION_URL = YOUR_AZURE_FUNCTION_URL
AZURE_FUNCTION_KEY = YOUR_AZURE_FUNCTION_KEY
```


----
### Create Azure Cosmos DB
1. Open Azure Portal.
2. Search for Azure Cosmos DB.
3. Select Create.
4. Select Azure Cosmos DB for NoSQL.
5. Select the required subscription and resource group.
6. Enter a globally unique account name.
7. Choose an Azure region permitted by your subscription.
8. Configure the required capacity and networking settings.
9. Create the account.

#### Create database and container
Inside your Cosmos DB account:
1. Open Data Explorer.
2. Create a new database.
3. Create a container inside that database.
4. Configure the partition key: `/projectId`
5. Enable large partition keys if required by your existing configuration.
6. Create the container.

#### Connect Cosmos DB to Java
Obtain the following from Azure Portal:
- Cosmos DB endpoint URI.
- Primary key (or configure managed identity).
- Database name.
- Container name.

Store credentials in `application.yml` or environment variables. In our live application it is stored in `core/patchflow` in [Patchflow](https://github.com/Temavrix/PatchFlow):
```
COSMOS_ENDPOINT=YOUR_COSMOS_ENDPOINT
COSMOS_KEY=YOUR_COSMOS_KEY
COSMOS_DATABASE=YOUR_DATABASE_NAME
COSMOS_CONTAINER=YOUR_CONTAINER_NAME

OR in application.yml:

spring:
  application:
    name: patchflow
  cloud:
    azure:
      cosmos:
        endpoint: ${COSMOS_ENDPOINT:YOUR_COSMOS_ENDPOINT}
        key: ${COSMOS_KEY:YOUR_COSMOS_KEY}
        database: ${COSMOS_DATABASE_NAME:YOUR_COSMOS_DATABASE_NAME}
```
-----
-----

## AWS Development and Deployment Guide
These steps are only applicable to the folders of `NuvinFirebaseAuthorizer` and `NuvinMailClassifier`.

### Configure AWS CLI
Run these commands in PowerShell
```
aws configure
```
Enter your AWS access key, secret key, region, and output format (json).

Set the variables used throughout the deployment:
```
$REGION = "SET_REGION"
$REPOSITORY = "nuvin-email-classifier"
$FUNCTION_NAME = "NuvinEmailClassifier"
$ROLE_NAME = "nuvin-email-classifier-lambda-role"

$ACCOUNT_ID = aws sts get-caller-identity --query Account --output text

$ECR_URI = "$ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com"
$IMAGE_URI = "$ECR_URI/${REPOSITORY}:latest"
```
Check your AWS identity:
```
aws sts get-caller-identity
```

### Build the Docker image
Check Docker and build the image for AWS Lambda's Linux x86_64 environment:
```
docker --version

docker buildx build `
    --platform linux/amd64 `
    --provenance=false `
    --load `
    -t nuvin-email-classifier:latest `
    .
```
Verify that the image exists and test the container locally::
```
docker run --rm -p 9000:8080 nuvin-email-classifier:latest
```

In another PowerShell window, you can send a local Lambda test request:
```
Invoke-RestMethod `
    -Method Post `
    -Uri "http://localhost:9000/2015-03-31/functions/function/invocations" `
    -ContentType "application/json" `
    -Body '{"body":"{\"emails\":[{\"id\":\"test001\",\"subject\":\"Urgent project deadline\",\"body\":\"Please complete this immediately.\"}]}"}'
```

### Create the ECR repository
ECR is where AWS stores your Docker image.
```
aws ecr create-repository `
    --repository-name $REPOSITORY `
    --region $REGION `
    --image-scanning-configuration scanOnPush=true `
    --image-tag-mutability MUTABLE
```
If the repository already exists, don't create it again and verify it:
```
aws ecr describe-repositories `
    --repository-names $REPOSITORY `
    --region $REGION
```

### Log in to AWS ECR
Authenticate Docker with AWS:
```
aws ecr get-login-password --region $REGION |
    docker login --username AWS --password-stdin $ECR_URI
```

### Tag and push the Docker image
Tag your local image:
```
docker tag nuvin-email-classifier:latest $IMAGE_URI
```
Push it to ECR and verify the uploaded image:
```
docker push $IMAGE_URI

aws ecr describe-images `
    --repository-name $REPOSITORY `
    --region $REGION `
    --output table
```

### Create the Lambda execution role
Create a trust policy file:
```
@'
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "lambda.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
'@ | Set-Content -Encoding ascii trust-policy.json
```
Create the role and attach the basic Lambda logging policy:
```
aws iam create-role `
    --role-name $ROLE_NAME `
    --assume-role-policy-document file://trust-policy.json

aws iam attach-role-policy `
    --role-name $ROLE_NAME `
    --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```
Get the role ARN:
```
$ROLE_ARN = aws iam get-role `
    --role-name $ROLE_NAME `
    --query "Role.Arn" `
    --output text
```

### Create the DynamoDB table
MailsBox uses NuvinEmailClassifier as the table name stored in DynamoDB.
```
aws dynamodb create-table `
    --table-name NuvinEmailClassifier `
    --attribute-definitions `
        AttributeName=userId,AttributeType=S `
        AttributeName=emailId,AttributeType=S `
    --key-schema `
        AttributeName=userId,KeyType=HASH `
        AttributeName=emailId,KeyType=RANGE `
    --billing-mode PAY_PER_REQUEST `
    --region $REGION
```
Wait until the table is active and Verify:
```
aws dynamodb wait table-exists `
    --table-name NuvinEmailClassifier `
    --region $REGION

aws dynamodb describe-table `
    --table-name NuvinEmailClassifier `
    --region $REGION
```
Retrieve the table ARN:
```
$TABLE_ARN = aws dynamodb describe-table `
    --table-name NuvinEmailClassifier `
    --region $REGION `
    --query "Table.TableArn" `
    --output text
```

### Give Lambda permission to access DynamoDB
Create the policy document:
```
@"
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Resource": "$TABLE_ARN",
      "Action": [
        "dynamodb:PutItem",
        "dynamodb:GetItem",
        "dynamodb:UpdateItem",
        "dynamodb:Query"
      ]
    }
  ]
}
"@ | Set-Content -Encoding ascii dynamodb-policy.json
```
Attach and verify the policy:
```
aws iam put-role-policy `
    --role-name $ROLE_NAME `
    --policy-name NuvinDynamoDBAccess `
    --policy-document file://dynamodb-policy.json

aws iam get-role-policy `
    --role-name $ROLE_NAME `
    --policy-name NuvinDynamoDBAccess
```

### Connect DynamoDB inside lambda_function.py
This is the Python connection code used by the classifier Lambda:
```
import boto3

dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)

table = dynamodb.Table("NuvinEmailClassifier")
```
The classifier saves each result using the authenticated Firebase UID and Gmail message ID:
```
table.put_item(
    Item={
        "userId": user_id,
        "emailId": email_id,
        "subject": subject,
        "priority": prediction["priority"],
        "confidence": Decimal(str(prediction["confidence"])),
        "classifiedAt": datetime.now(timezone.utc).isoformat()
        "expiresAt": int(now.timestamp()) + 172800
    }
)
```
This is what makes the classification records persistent between Lambda invocations adding `"expiresAt": int(now.timestamp()) + 172800` allows to disappear at the exact 48-hour mark

### Create the classifier Lambda function
Get the role ARN if you haven't already and Create the Lambda function using the ECR image:
```
$ROLE_ARN = aws iam get-role `
    --role-name $ROLE_NAME `
    --query "Role.Arn" `
    --output text

aws lambda create-function `
    --function-name NuvinEmailClassifier `
    --package-type Image `
    --code ImageUri=$IMAGE_URI `
    --role $ROLE_ARN `
    --architectures x86_64 `
    --memory-size 2048 `
    --timeout 30 `
    --region $REGION
```

### Create the Firebase authorizer Lambda (NuvinFirebaseAuthorizer)
The authorizer Docker project was built and pushed separately, using the same Docker-to-ECR process as the classifier.   
For this project, the equivalent commands are:
```
$AUTH_REPOSITORY = "nuvin-firebase-authorizer"
$AUTH_IMAGE = "$ECR_URI/${AUTH_REPOSITORY}:latest"

docker buildx build `
    --platform linux/amd64 `
    --provenance=false `
    --load `
    -t nuvin-firebase-authorizer:latest `
    .

docker tag nuvin-firebase-authorizer:latest $AUTH_IMAGE

docker push $AUTH_IMAGE

aws lambda update-function-configuration `
    --function-name NuvinFirebaseAuthorizer `
    --environment "Variables={FIREBASE_PROJECT_ID=YOUR_FIREBASE_PROJECT_ID}" `
    --region $REGION
```
The authorizer validates the Firebase token and returns the authenticated UID in its response context. API Gateway passes that UID to the classifier Lambda.

### Create the API Gateway HTTP API
```
$API_NAME = "NuvinEmailClassifierAPI"

aws apigatewayv2 create-api `
    --name $API_NAME `
    --protocol-type HTTP `
    --description "HTTP API for Nuvin email priority classification" `
    --region $REGION

$API_ID = aws apigatewayv2 get-apis `
    --region $REGION `
    --query "Items[?Name=='NuvinEmailClassifierAPI'].ApiId | [0]" `
    --output text
```

### Create the Lambda integration
```
$LAMBDA_ARN = aws lambda get-function `
    --function-name NuvinEmailClassifier `
    --region $REGION `
    --query "Configuration.FunctionArn" `
    --output text

$INTEGRATION = aws apigatewayv2 create-integration `
    --api-id $API_ID `
    --integration-type AWS_PROXY `
    --integration-uri $LAMBDA_ARN `
    --payload-format-version "2.0" `
    --region $REGION `
    --output json | ConvertFrom-Json

$INTEGRATION_ID = $INTEGRATION.IntegrationId
```

### Allow API Gateway to invoke the classifier Lambda
```
aws lambda add-permission `
    --function-name NuvinEmailClassifier `
    --statement-id AllowAPIGatewayInvoke `
    --action lambda:InvokeFunction `
    --principal apigateway.amazonaws.com `
    --source-arn "arn:aws:execute-api:${REGION}:$ACCOUNT_ID:${API_ID}/*/*/classify" `
    --region $REGION
```

### Create the Firebase API Gateway authorizer
Retrieve the authorizer Lambda ARN and Create the authorizer invocation URI:
```
$AUTH_LAMBDA_ARN = aws lambda get-function `
    --function-name NuvinFirebaseAuthorizer `
    --region $REGION `
    --query "Configuration.FunctionArn" `
    --output text

$AUTH_URI = "arn:aws:apigateway:${REGION}:lambda:path/2015-03-31/functions/${AUTH_LAMBDA_ARN}/invocations"

$AUTHORIZER = aws apigatewayv2 create-authorizer `
    --api-id $API_ID `
    --name FirebaseTokenAuthorizer `
    --authorizer-type REQUEST `
    --authorizer-uri $AUTH_URI `
    --identity-source '$request.header.Authorization' `
    --authorizer-payload-format-version "2.0" `
    --enable-simple-responses `
    --authorizer-result-ttl-in-seconds 0 `
    --region $REGION `
    --output json | ConvertFrom-Json

$AUTHORIZER_ID = $AUTHORIZER.AuthorizerId
```

### Allow API Gateway to invoke the Firebase authorizer Lambda
```
aws lambda add-permission `
    --function-name NuvinFirebaseAuthorizer `
    --statement-id AllowAPIGatewayAuthorizer `
    --action lambda:InvokeFunction `
    --principal apigateway.amazonaws.com `
    --source-arn "arn:aws:execute-api:${REGION}:$ACCOUNT_ID:${API_ID}/authorizers/${AUTHORIZER_ID}" `
    --region $REGION
```

### Create the API Gateway route
```
$ROUTE = aws apigatewayv2 create-route `
    --api-id $API_ID `
    --route-key "POST /classify" `
    --target "integrations/$INTEGRATION_ID" `
    --authorization-type CUSTOM `
    --authorizer-id $AUTHORIZER_ID `
    --region $REGION `
    --output json | ConvertFrom-Json
```

### Create the production stage
To create and verify it:
```
aws apigatewayv2 create-stage `
    --api-id $API_ID `
    --stage-name prod `
    --auto-deploy `
    --region $REGION

aws apigatewayv2 get-stages `
    --api-id $API_ID `
    --region $REGION
```

### Update Lambda whenever you change the classifier code
After editing lambda_function.py:
* Step 1 — Build a new image
```
docker buildx build `
    --platform linux/amd64 `
    --provenance=false `
    --load `
    -t nuvin-email-classifier:latest `
    .
```
* Step 2 — Tag the image
```
docker tag nuvin-email-classifier:latest $IMAGE_URI
```
* Step 3 — Log in to ECR
```
aws ecr get-login-password --region $REGION |
    docker login --username AWS --password-stdin $ECR_URI
```
* Step 4 — Push the new image
```
docker push $IMAGE_URI
```
* Step 5 — Update the Lambda function
```
aws lambda update-function-code `
    --function-name NuvinEmailClassifier `
    --image-uri $IMAGE_URI `
    --region $REGION
```
* Step 6 — Wait for the update
```
aws lambda wait function-updated `
    --function-name NuvinEmailClassifier `
    --region $REGION
```
* Verify the deployed image:
```
aws lambda get-function `
    --function-name NuvinEmailClassifier `
    --region $REGION `
    --query "Code.ImageUri" `
    --output text
```


### Suspend Nuvin AWS API
When you're finished using the classifier, run this in PowerShell:
```
aws apigatewayv2 delete-stage `
    --api-id YOUR_API_ID `
    --stage-name prod `
    --region ap-south-1
```

This removes the production endpoint. It does not delete either Lambda function, the authorizer, ECR images, or API configuration. AWS documents stage deletion and recreation as supported operations. 

### Resume Nuvin AWS API
Whenever you need the classifier again, run:
```
aws apigatewayv2 create-stage `
    --api-id YOUR_API_ID `
    --stage-name prod `
    --auto-deploy `
    --region ap-south-1
```

Your original API endpoint will become available again through:
```
https://YOUR_API_ID.execute-api.ap-south-1.amazonaws.com/prod/classify
```


#### Verify your AWS resources
These commands help check whether your services exist and are configured.

Lambda functions:
```
aws lambda list-functions `
    --region $REGION `
    --query "Functions[*].FunctionName" `
    --output table
```

ECR repositories:
```
aws ecr describe-repositories `
    --region $REGION `
    --output table
```

DynamoDB tables:
```
aws dynamodb list-tables `
    --region $REGION `
    --output table
```

DynamoDB records:
```
aws dynamodb scan `
    --table-name NuvinEmailClassifier `
    --region $REGION `
    --output json
```

API Gateway routes:
```
aws apigatewayv2 get-routes `
    --api-id $API_ID `
    --region $REGION
```

API Gateway integrations:
```
aws apigatewayv2 get-integrations `
    --api-id $API_ID `
    --region $REGION
```

API Gateway authorizers:
```
aws apigatewayv2 get-authorizers `
    --api-id $API_ID `
    --region $REGION
```

Lambda logs:
```
aws logs describe-log-groups `
    --log-group-name-prefix "/aws/lambda/NuvinEmailClassifier" `
    --region $REGION
```