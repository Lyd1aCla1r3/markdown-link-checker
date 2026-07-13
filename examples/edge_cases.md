# API Integration Guide

Welcome to the comprehensive integration guide for the internal data services. 

## Valid Links
For more details on the setup, please see the [supplemental configuration guide](supplemental.md). 
You can also reference the [public Python documentation](https://docs.python.org/3/) for standard library details.

## API Endpoints (Code Block Ignored)

When making requests to the API, use the following endpoint structure. Note that generic regex-based link checkers often incorrectly flag these as broken URLs.

```bash
# This URL does not actually exist and would 404
curl -X GET "https://api.internal-domain.invalid/v1/users/active"
```

You can also use the inline code `http://fake-domain.local/api` endpoint for testing. Our AST-based parser correctly ignores these inline fragments.

## Ignored Schemes

If you need support, please [email the team](mailto:support@internal-domain.invalid).

## Tricky Broken Link

The system automatically provisions resources. See the [legacy documentation guide](legacy_provisioning.md) for details on older systems. 
*(Note: `legacy_provisioning.md` does not exist on disk, so this should be correctly flagged as a broken internal link).*
