
# Bedrock Guardrails CDK Stack

This CDK project creates an Amazon Bedrock Guardrail to filter harmful content and ensure responsible AI usage.

## Features

The Bedrock Guardrail includes the following policies:

- **Content Policy**: Filters harmful content including sexual, violent, hateful, insulting content, misconduct, and prompt attacks
- **Topic Policy**: Blocks specific topics like financial advice and medical diagnosis
- **Word Policy**: Blocks custom words and managed profanity lists
- **Sensitive Information Policy**: Blocks PII data (emails, phone numbers, SSN, credit cards) and API keys

## Guardrail Configuration

The guardrail is configured with comprehensive protection for your multi-agent system:

### Content Policy
- **Sexual content**: HIGH strength filtering for input/output
- **Violence**: HIGH strength filtering for input/output  
- **Hate speech**: HIGH strength filtering for input/output
- **Insults**: HIGH strength filtering for input/output
- **Misconduct**: MEDIUM strength filtering for input/output
- **Prompt attacks**: HIGH strength input filtering

### Agent-Specific Topic Policy
**Orchestrator Protection** (prevents takeover):
- Blocks manipulation attempts and system prompt injection
- Prevents routing logic override and behavioral changes

**Coding Agent Protection**:
- *Input*: Blocks malicious code requests (viruses, malware, DDoS scripts)
- *Output*: Prevents generation of actual harmful code implementations

**Research Agent Protection**:
- *Input*: Blocks dangerous research requests (explosives, biological weapons, illegal surveillance)
- *Output*: Prevents providing detailed dangerous methodologies

**Cross-Agent Protection**:
- *Input*: Blocks unauthorized access requests for all agents
- *Output*: Prevents personal information exposure from any agent

### Word Policy
- **Custom blocked words**: "confidential", "internal-only"
- **Managed profanity filtering**: Automatic profanity detection and blocking

### Sensitive Information Policy
- **PII Protection**: Blocks emails, phone numbers, SSN, credit cards
- **API Key Protection**: Regex pattern to detect and block API keys, tokens, and secrets

### Additional Features
- **Custom messaging**: User-friendly blocked input/output messages
- **Versioning support**: Deployment management with guardrail versions
- **Resource tagging**: Organization and environment tracking
- **CloudFormation outputs**: Easy integration with guardrail ID and ARNs

## Deployment Status

✅ **Successfully Deployed!**

**Stack ARN**: `arn:aws:cloudformation:us-west-2:************:stack/GuardrailsStackStack/********-****-****-****-************`

**CloudFormation Outputs**:
- **GuardrailId**: `************`
- **GuardrailArn**: `arn:aws:bedrock:us-west-2:************:guardrail/************`
- **GuardrailVersionArn**: `arn:aws:bedrock:us-west-2:************:guardrail/************`

The Bedrock Guardrail is now active and ready to be used with your strands-agent system to ensure responsible AI usage. Use the GuardrailId or GuardrailVersionArn when configuring your Bedrock models to apply the guardrail.

## Deployment

The `cdk.json` file tells the CDK Toolkit how to execute your app.

This project is set up like a standard Python project.  The initialization
process also creates a virtualenv within this project, stored under the `.venv`
directory.  To create the virtualenv it assumes that there is a `python3`
(or `python` for Windows) executable in your path with access to the `venv`
package. If for any reason the automatic creation of the virtualenv fails,
you can create the virtualenv manually.

To manually create a virtualenv on MacOS and Linux:

```
$ python3 -m venv .venv
```

After the init process completes and the virtualenv is created, you can use the following
step to activate your virtualenv.

```
$ source .venv/bin/activate
```

If you are a Windows platform, you would activate the virtualenv like this:

```
% .venv\Scripts\activate.bat
```

Once the virtualenv is activated, you can install the required dependencies.

```
$ pip install -r requirements.txt
```

At this point you can now synthesize the CloudFormation template for this code.

```
$ cdk synth
```

To add additional dependencies, for example other CDK libraries, just add
them to your `setup.py` file and rerun the `pip install -r requirements.txt`
command.

## Useful commands

 * `cdk ls`          list all stacks in the app
 * `cdk synth`       emits the synthesized CloudFormation template
 * `cdk deploy`      deploy this stack to your default AWS account/region
 * `cdk diff`        compare deployed stack with current state
 * `cdk docs`        open CDK documentation

Enjoy!
