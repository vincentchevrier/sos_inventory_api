# SOS Inventory API Documentation

> **Source**: [SOS Inventory Developer Portal](https://developer.sosinventory.com/apidoc)
>
> **Base URL**: `https://api.sosinventory.com/api/v2/{endpoint}`
>
> **Throttle limit**: One request per 500ms minimum. Returns 200 with "Throttle limit exceeded" if violated.
>
> **Authentication**: OAuth2 Bearer token in request header
>
> **Max results per query**: 200 (use `start` parameter for pagination)

---

## Table of Contents

- [Overview](#overview)
- [Authentication](#authentication)
- [Adjustment](#adjustment)
- [Build](#build)
- [Customer](#customer)
- [Estimate](#estimate)
- [Invoice](#invoice)
- [Item](#item)
- [Item Receipt](#item-receipt)
- [Job](#job)
- [Lot](#lot)
- [Pick Ticket](#pick-ticket)
- [Process](#process)
- [Purchase Order](#purchase-order)
- [Rental](#rental)
- [Rental Return](#rental-return)
- [Return](#return)
- [Return To Vendor](#return-to-vendor)
- [Rma](#rma)
- [Sales Order](#sales-order)
- [Sales Receipt](#sales-receipt)
- [Serial Number](#serial-number)
- [Shipment](#shipment)
- [Transfer](#transfer)
- [Vendor](#vendor)
- [Work Order](#work-order)
- [References](#references)

---

## Overview

**Access**

To access the v2 API, you must obtain an access token by following the steps outlined in the Authentication section.

Once you have this access token, make all your API calls with this token in the header of the request. The header should have the format of:

```
Authorization: Bearer {access_token}
Host: api.sosinventory.com
```

For example:

```
Authorization: Bearer JdqRERTTeJ86Ci
Host: api.sosinventory.com
```
**Usage**

All calls to the v2 API follow the URL pattern below:

```
https://api.sosinventory.com/api/v2/{endpoint}
```
**Throttling**

To ensure responsiveness for all SOS Inventory customers, you must not issue API requests more frequently than every 500ms. More frequent requests will not be executed. They will return a 200 status code with the message, “Throttle limit exceeded.”

---

## Authentication

Note: This document refers to the v2 API for SOS Inventory. This API supports all of the transactions available in the application.

The rest of this section makes reference to your client ID and client secret. You can find the list of your registered applications, along with their client IDs and secrets, in the MY APPS section of this Developer Portal.

1.

Have the user authorize your client id. Direct the user's browser to
https://api.sosinventory.com/oauth2/authorize?response_type=code&client_id=[client id]&redirect_uri=[redirect uri]

where the redirect URI is a secure URL (https). If the redirect URI is left blank, it will default to the SOS Inventory app. Do not leave the square braces around the URI. An example of this option is redirect_uri=https://live.sosinventory.com/.

The API's access privileges will match those of the user authorizing the request. If you wish to limit the API access, create an SOS user account with the API permissions you are willing to grant. This account should be utilized whenever you authorize access to the API.

After completing the authorization process, SOS will redirect the user to the optional redirect URL. It contains a query string with the authorization code for obtaining an access token. This authorization code can be used only once and is only valid for 24 hours.

2.

Make an API call to convert your authorization code into an access token.
POST https://api.sosinventory.com/oauth2/token

Your request should have a header containing:

```
Content-Type: application/x-www-form-urlencoded
Host: api.sosinventory.com
```

The body of the request should be on one line with no extra lines at the end and contain the following data:

```
grant_type=authorization_code
```
&client_id=[client id]
&client_secret=[client secret]
&code=[authorization code]
&redirect_uri=[redirect uri from authorization call]

The response body will be JSON encoded like:

```json
{
 "access_token": "JdqRERTTeJ86Cisg...",
 "token_type": "bearer",
 "expires_in": 7775999,
 "refresh_token": "vk1yx21bf0ZgvLJj7G..."
}
```


The access token is good for 90 days. Before it expires, use the refresh token to obtain new access and refresh tokens (see #4 below).

3.

Make a test API call to retrieve all the items from the account.
GET https://api.sosinventory.com/api/v2/item

Your request should have the following header items:

```
Content-Type: application/x-www-form-urlencoded
Host: api.sosinventory.com
Authorization: Bearer [access_token]
```

4.

To use the refresh_token to obtain a new access token, make the following API call:
POST https://api.sosinventory.com/oauth2/token

Your request should have a header containing:

```
Content-Type: application/x-www-form-urlencoded
Host: api.sosinventory.com
```

and a body with the following data:

```
grant_type=refresh_token
```
&refresh_token=[refresh_token]

The response body will be JSON encoded, with a new access token and refresh token:

```json
{
 "access_token": "b7d902daf4...",
 "token_type": "bearer",
 "expires_in": 7775999,
 "refresh_token": "a814b9d7e5d241af..."
}
```


---

## Adjustment

Inventory adjustments allow you to modify the quantity and/or cost basis of inventory on hand. You should use inventory adjustments sparingly, as most often inventory will be added or removed through item receipts and shipments.

### Object

#### Adjustment object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The adjustment number for this record.  If you wish to use the automatic numbering capability  on creation of an adjustment, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`total`** *(number)*
  Total cost basis for this adjustment.


- **`account`** *(reference)*
  The adjustment account used for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`department`** *(reference)*
  The department for this transaction.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of adjustment line items)*
  The lines for the adjustment.  See object structure below.


#### Adjustment line item object
- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.

The unique identifier for this adjustment line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the adjustment transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`description`** *(string)*
  The item description.


- **`quantityDiff`** *(decimal)*
  The adjustment amount for this line.


- **`newQuantity`** *(decimal)*
  The new quantity for this item.


- **`valueDiff`** *(decimal)*
  The cost basis adjustment for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  The bin used for this item adjustment.


- **`lot`** *(reference)*
  The lot used for this item adjustment.


- **`serials`** *(array of references)*
  The serials being adjusted for this item.  You cannot add serials to inventory with adjustments.


**Example JSON**

```json
{ 
  "id":853,
  "starred":0,
  "syncToken":0,
  "number":"",
  "date":"2019-10-09T15:29:07",
  "total":1,
  "account":{ 
    "id":47,
    "name":"Inventory Shrinkage"
  },
  "location":{ 
    "id":35,
    "name":"Warehouse"
  },
  "department":null,
  "comment":"",
  "customFields":null,
  "archived":false,
  "summaryOnly":false,
  "hasSignature":false,
  "lines":[ 
    { 
      "id":12,
      "linenumber":0,
      "item":{ 
        "id":200,
        "name":"Widget"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "lot":null,
      "bin":null,
      "description":null,
      "quantityDiff":-1.00000,
      "newQuantity":0.0,
      "valueDiff":1,
      "uom":null,
      "serials":[]
    }
  ]
}
```


### Create

Creates a new adjustment.

```
POST /api/v2/adjustment
```


The post body should include the required fields of the adjustment object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the adjustment object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Item) cannot be created in this Create Adjustment transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Adjustment transaction.

A successful call returns the newly created adjustment.

### Query

Returns a list of adjustment objects.

```
GET /api/v2/adjustment
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of adjustment objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/adjustment?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, or location name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`status`** *(open/closed)*
  Filters the results by whether the transaction is open or closed.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single adjustment object if a valid id is provided.

```
GET /api/v2/adjustment/:id
```


Example:


```
GET /api/v2/adjustment/123
```


### Update

Updates a specific adjustment by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/adjustment/:id
```


Example:


```
PUT /api/v2/adjustment/123
```


Note that new referenced records (Item) cannot be created in this Create Adjustment transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Adjustment transaction.

This call returns the updated Adjustment object.

### Delete

Deletes a specific adjustment provided by id.

```
DELETE /api/v2/adjustment/:id
```


Example:


```
DELETE /api/v2/adjustment/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Build

A build transaction uses raw materials to assemble a finished good. This transaction results in a decrease in the inventory of the raw materials and an increase in the inventory of the assembled item.

### Object

#### Build object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The build number for this record.  If you wish to use the automatic numbering capability  on creation of an build, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`location`** *(reference)*
  Location for this transaction.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`department`** *(reference)*
  The department for this transaction.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`comment`** *(string)*
  Comment field about transaction. For in-house use.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`total`** *(number)*
  Total inputs on this build.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`outputs`** *(array of manufacturing line items)*
  The output line for this build. See object structure below.


- **`inputs`** *(array of manufacturing line items)*
  The input lines for this build. See object structure below.


#### Build line item object
- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.

The unique identifier for this build line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the build transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`worker`** *(reference)*
  The worker assigned to this line.


- **`tax`** *(tax information object)*
  Unused.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`notes`** *(string)*
  Notes for this build. Used on input lines.


- **`quantity`** *(decimal)*
  The quantity for this line.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the volume value.


- **`waste`** *(boolean)*
  Unused.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  The bin used for this item build.


- **`lot`** *(reference)*
  The lot used for this item build.


- **`lotExpiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The date this lot expires.


- **`serials`** *(array of references)*
  The serials being used or built for this item.


**Example JSON**

```json
{ 
  "id":123,
  "starred":0,
  "syncToken":0,
  "number":"B1239",
  "date":"2019-10-07T02:43:00",
  "location":{ 
    "id":1,
    "name":"Texas"
  },
  "job":null,
  "workcenter":null,
  "department":null,
  "linkedTransaction":null,
  "comment":null,
  "customFields":[ 
    { 
      "id":31,
      "name":"Build/Field",
      "value":null,
      "dataType":"Text"
    }
  ],
  "total":0.0,
  "archived":false,
  "summaryOnly":false,
  "hasSignature":false,
  "outputs":[ 
    { 
      "id":858,
      "lineNumber":1,
      "item":{ 
        "id":451,
        "name":"Widget"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":"2",
      "notes":"",
      "quantity":2.00000,
      "weight":0.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":null,
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[]
    }
  ],
  "inputs":[ 
    { 
      "id":3371,
      "lineNumber":1,
      "item":{ 
        "id":5,
        "name":"Widget (2)"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":"Widget assembly",
      "notes":null,
      "quantity":2.00000,
      "weight":0.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":null,
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[ ]
    },
    { 
      "id":3373,
      "lineNumber":2,
      "item":{ 
        "id":23,
        "name":"Hammer"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":"Hammer",
      "notes":null,
      "quantity":6.00000,
      "weight":12.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":{ 
        "id":1,
        "name":"Ea"
      },
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[ 
      ]
    }
  ]
}
```


### Create

Creates a new build.

```
POST /api/v2/build
```


The post body should include the required fields of the build object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the build object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Item) cannot be created in this Create Build transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Build transaction.

A successful call returns the newly created build.

### Query

Returns a list of build objects.

```
GET /api/v2/build
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of build objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/build?start=101&maxresults=100&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, location name, or output item name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single build object if a valid id is provided.

```
GET /api/v2/build/:id
```


Example:


```
GET /api/v2/build/123
```


### Update

Updates a specific build by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/build/:id
```


Example:


```
PUT /api/v2/build/123
```


Note that new referenced records (Item) cannot be created in this Create Build transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Build transaction.

This call returns the updated Build object.

### Delete

Deletes a specific build provided by id.

```
DELETE /api/v2/build/:id
```


Example:


```
DELETE /api/v2/build/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Customer

### Object

#### Customer object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided when creating a customer.


- **`starred`** *(integer)*
  Indicates if this customer has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be 1 color of star or 3 colors of star. See  company setting in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`name`** *(string)*
  The name by which you look up this customer.


- **`fullname`** *(string)*
  Customer name with parent added.


- **`parent`** *(reference)*
  Refers to the parent customer of this customer record.


- **`sublevel`** *(integer)*
  The number of levels between this customer and the highest-level customer.


- **`email`** *(string)*
  Self-explanatory.


- **`website`** *(string)*
  Include the entire address, like "http://www.acompany.com".


- **`phone`** *(string)*
  Self-explanatory. No format is enforced.


- **`altPhone`** *(string)*
  Self-explanatory. No format is enforced.


- **`fax`** *(string)*
  Self-explanatory. No format is enforced.


- **`companyName`** *(string)*
  Self-explanatory.


- **`contact`** *(contact)*
  The person to contact regarding this customer.


- **`billing`** *(company address)*
  The customer's billing address.


- **`shipping`** *(company address)*
  Customer's shipping address.


- **`terms`** *(reference)*
  Payment terms.


- **`priceTier`** *(reference)*
  The price tier to which this customer has been assigned.


- **`paymentMethod`** *(reference)*
  The default method of payment for this customer.


- **`salesRep`** *(reference)*
  Sales representative for this customer.


- **`customerType`** *(reference)*
  Customer type assigned to this customer.


- **`resaleNumber`** *(string)*
  Self-explanatory.


- **`contractorNumber`** *(string)*
  Self-explanatory.


- **`businessLicense`** *(string)*
  Self-explanatory.


- **`foundUsVia`** *(string)*
  The advertising or marketing avenue that led the customer to your business.


- **`currency`** *(reference)*
  Currency used for customer, if multicurrency is enabled.


- **`tax`** *(customer tax status)*
  Indicates whether the customer is taxable and, if so, the tax type.


- **`taxExemptReasonId`** *(string)*
  If you sync SOS Inventory with QuickBooks and your account is enabled for automated sales tax, you must provide a tax exempt reason ID on creates and updates, if the customer is not taxable. See the SOS Inventory or QuickBooks documentation or the respective applications for the list of valid 1- or 2-digit codes (as a string).


- **`creditHold`** *(boolean)*
  True if customer is currently on credit hold, false if not.


- **`billWithParent`** *(boolean)*
  True if customer is to be billed with the parent customer. If false, this customer will be billed separately.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this customer, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this customer, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`notes`** *(string)*
  The company’s internal notes about the customer. These notes are not visible to the customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`altAddresses`** *(array of customer addresses)*
  See billing or shipping addresses for address format.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`hasChildren`** *(boolean)*
  True if “child” customer records are associated with this customer, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "name": "ABC Plastics",
    "fullname": "",
    "parent": {
      "id": 311,
      "name": "ABC Products/ABC Plastics"
    },
    "sublevel": 1,
    "email": "mike@abcplastics.com",
    "website": "https://abc.com",
    "phone": "817-555-1212",
    "mobile": "817-555-2121",
    "altPhone": null,
    "fax": null,
    "companyName": "ABC Plastic Products, Inc.",
    "contact" {
      "title": "Mr",
      "firstName": "Mike",
      "lastName": "Mills",
      "suffix": null
    },
    "billing": {
      "line1": "123 Main St",
      "line2": null,
      "line3": null,
      "line4": null,
      "line5": null,
      "city": "Syracuse",
      "stateProvince": "NY",
      "postalCode": "13202",
      "country": "US"
    },
    "shipping": {
      "line1": "123 Main St",
      "line2": null,
      "line3": null,
      "line4": null,
      "line5": null,
      "city": "Syracuse",
      "stateProvince": "NY",
      "postalCode": "13202",
      "country": "US"
    },
    "terms": {
      "id": 11,
      "name": "NET 30"
    },
    "priceTier": {
      "id": 21,
      "name": "A2"
    },
    "paymentMethod": {
      "id": 7,
      "name": "Check"
    },
    "salesRep": {
      "id": 19,
      "name": "Sally Sails"
    },
    "customerType": {
      "id": 3,
      "name": "Wholesale"
    },
    "resaleNumber": "B4829-91941",
    "contractorNumber": null,
    "businessLicense": null,
    "foundUsVia": "I-70 billboard",
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "tax": {
      "taxable": true,
      "taxCode": {
        "id": 5,
        "name": "Sales Tax"
      }
    },
    "creditHold": false,
    "billWithParent": true,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "notes": null,
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "altAddresses": [],
    "archived": false,
    "hasChildren": false,
    "summaryOnly": false,
  }
```


### Create

Creates a new customer.

```
POST /api/v2/customer
```


The post body should include the required fields of the customer object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the customer object or for the line items, as these ids will be assigned by the system.

A successful call returns the newly created customer.

### Query

Returns a list of customer objects.

```
GET /api/v2/customer
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of customer objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/customer?start=101&maxresults=100&summary=yes&archived=no&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: name, fullName, or notes.


- **`name`** *(string)*
  This parameter will filter the results by matches of the name or fullname fields.


- **`email`** *(string)*
  This parameter will filter the results by matches of the customer's email.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single customer object if a valid id is provided.

```
GET /api/v2/customer/:id
```


Example:


```
GET /api/v2/customer/123
```


### Update

Updates a specific customer by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/customer/:id
```


Example:


```
PUT /api/v2/customer/123
```


This call returns the updated Customer object.

### Delete

Deletes a specific customer provided by id.

```
DELETE /api/v2/customer/:id
```


Example:


```
DELETE /api/v2/customer/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Estimate

An estimate is a quotation to a customer, or an offer to provide products or services at a specified price. The terms of an estimate (binding, non-binding, etc.) are set by your company policies.

### Object

#### Estimate object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a estimate, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`createCustomerIfNotFound`** *(boolean)*
  If true, and the customer is not found, this option will create a new customer record. Only valid on POST.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`currency`** *(reference)*
  Currency used for transaction, if multicurrency is enabled.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  This comment is not visible to the customer on SOS-generated PDFs and emails, but the comment does appear on customer statements generated in QuickBooks.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subTotal`** *(decimal)*
  Subtotal for transaction.


- **`discountPercent`** *(decimal)*
  Discount percentage field.


- **`discountAmount`** *(decimal)*
  Discount amount field.


- **`taxPercent`** *(decimal)*
  Tax percentage field.


- **`taxAmount`** *(decimal)*
  Tax amount field.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`total`** *(decimal)*
  Transaction total.


- **`discountTaxable`** *(boolean)*
  True if discount is taxable, false if not.


- **`shippingTaxable`** *(boolean)*
  True if shipping is taxable, false if not.


- **`status`** *(string)*
  The current status of the transaction. Options are "Accepted", "Pending", "Closed", or "Rejected".


- **`acceptedBy`** *(string)*
  Name of customer representative who accepted this estimate.


- **`acceptedDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date this estimate was accepted.


- **`expiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date this estimate expires.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`statusLink`** *(string)*
  Link to OrderFacts page for this transaction, if enabled.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this estimate, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this estimate, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`lines`** *(array of sales line items)*
  The lines for the estimate.  See object structure below.


#### Estimate line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this estimate line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the estimate transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this item for this line.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitprice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The sales amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listprice`** *(decimal)*
  The list price for this item.


- **`percentdiscount`** *(decimal)*
  The discount percentage applied to this line.


- **`uom`** *(reference)*
  The unit of measure for this line item.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "EST-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "salesRep": {
      "id": 12,
      "name": "Joe Smith"
    }
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": {
      "id": 7,
      "name": "Packaged Goods"
    }
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "exchangeRate": 1.00000000,
    "customerMessage": "5 items to be shipped separately",
    "comment": "Pricing per unit",
    "customerNotes": "lead time test",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "discountPercent": 0,
    "discountAmount": 0,
    "taxPercent": 8.25,
    "taxAmount": 0,
    "shippingAmount": 0,
    "total": 12,
    "discountTaxable": true,
    "shippingTaxable": true,
    "status": "pending",
    "acceptedBy": "Jimmy Wilkins"
    "acceptedDate": "2019-10-22T00:00:00",
    "expiration": "2019-10-24T00:00:00",
    "archived": false,
    "summaryOnly": false,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": {
          "id": 51,
          "name": "A62"
        },
        "workcenter": {
          "id": 10,
          "name": "Punch"
        },
        "tax": {
          "taxable": true,
          "taxCode": {
            "id": 1,
            "name": "TAX"
          },
        },
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12.00000,
        "amount": 12.00000,
        "cost": 1.00000,
        "margin": 1100.00000,
        "listprice": 0.00000,
        "percentdiscount": 0.00000
      }
    ]
  }
```


### Create

Creates a new estimate.

```
POST /api/v2/estimate
```


The post body should include the required fields of the estimate object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the estimate object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Estimate transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Estimate transaction.

A successful call returns the newly created estimate.

### Query

Returns a list of estimate objects.

```
GET /api/v2/estimate
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of estimate objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/estimate?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&channel=catalog&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


status
string: accepted/pending/closed/rejected

This will filter the results to only those estimates with the specified status.

summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`channel`** *(string)*
  Filters transactions according to the name of the channel.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single estimate object if a valid id is provided.

```
GET /api/v2/estimate/:id
```


Example:


```
GET /api/v2/estimate/123
```


### Update

Updates a specific estimate by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/estimate/:id
```


Example:


```
PUT /api/v2/estimate/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Estimate transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Estimate transaction.

This call returns the updated Estimate object.

### Delete

Deletes a specific estimate provided by id.

```
DELETE /api/v2/estimate/:id
```


Example:


```
DELETE /api/v2/estimate/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Invoice

An invoice is a bill to a customer requesting that they pay you a certain amount of money by a certain date.

### Object

#### Invoice object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a invoice, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`createCustomerIfNotFound`** *(boolean)*
  If true, and the customer is not found, this option will create a new customer record. Only valid on POST.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`terms`** *(reference)*
  Payment terms of this invoice


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date that payment is due for this invoice


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`currency`** *(reference)*
  Currency used for transaction, if multicurrency is enabled.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  This comment is not visible to the customer on SOS-generated PDFs and emails, but the comment does appear on customer statements generated in QuickBooks.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`customerPO`** *(string)*
  Customer's purchase order number.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subTotal`** *(decimal)*
  Subtotal for transaction.


- **`discountPercent`** *(decimal)*
  Discount percentage field.


- **`discountAmount`** *(decimal)*
  Deposit amount field.


- **`taxPercent`** *(decimal)*
  Tax percentage field.


- **`taxAmount`** *(decimal)*
  Tax amount field.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`trackingNumber`** *(string)*
  Shipping carrier's tracking number.


- **`shipDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Shipping amount field.


- **`shipMethod`** *(reference)*
  Shipping method for this return.


- **`total`** *(decimal)*
  Transaction total.


- **`discountTaxable`** *(boolean)*
  True if discount is taxable, false if not.


- **`shippingTaxable`** *(boolean)*
  True if shipping is taxable, false if not.


- **`dropship`** *(boolean)*
  True if order is drop shipped, false if not.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`statusLink`** *(string)*
  Link to OrderFacts page for this transaction, if enabled.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this invoice, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this invoice, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`lines`** *(array of sales line items)*
  The lines for the invoice.  See object structure below.


#### Invoice line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this invoice line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the invoice transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this item for this line.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item’s weight value” and add a period at the end of the phrase.


- **`volumeunit`** *(string)*
  The unit for the item’s volume value” and add a period at the end of the phrase.


- **`unitprice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The sales amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listprice`** *(decimal)*
  The list price for this item.


- **`percentdiscount`** *(decimal)*
  The percentage discount applied to this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "EST-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "terms": {
        "id": 10,
        "name": "Net 30"
    },
    "dueDate": "2019-06-17T00:00:00",
    "salesRep": {
      "id": 12,
      "name": "Joe Smith"
    }
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": {
      "id": 7,
      "name": "Packaged Goods"
    }
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "exchangeRate": 1.00000000,
    "customerMessage": "5 items to be shipped separately",
    "comment": "Pricing per unit",
    "customerNotes": "lead time test",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "customerPO": null,
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "discountPercent": 0,
    "discountAmount": 0,
    "taxPercent": 8.25,
    "taxAmount": 0,
    "shippingAmount": 20.00000,
    "trackingNumber": "12345",
    "shipDate": "2019-05-08T00:00:00",
    "shipMethod": {
        "id": 2,
        "name": "FedEx"
    },
    "total": 12,
    "discountTaxable": true,
    "shippingTaxable": true,
    "archived": false,
    "summaryOnly": false,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": {
          "id": 51,
          "name": "A62"
        },
        "workcenter": {
          "id": 10,
          "name": "Punch"
        },
        "tax": {
          "taxable": true,
          "taxCode": {
            "id": 1,
            "name": "TAX"
          },
        },
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12.00000,
        "amount": 12.00000,
        "cost": 1.00000,
        "margin": 1100.00000,
        "listprice": 0.00000,
        "percentdiscount": 0.00000
      }
    ]
  }
```


### Create

Creates a new invoice.

```
POST /api/v2/invoice
```


The post body should include the required fields of the invoice object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the invoice object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Invoice transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Invoice transaction.

A successful call returns the newly created invoice.

### Query

Returns a list of invoice objects.

```
GET /api/v2/invoice
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of invoice objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/invoice?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&channel=catalog&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


status
string: voided/notvoided

Filters the results by void status.

summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, customerPO, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single invoice object if a valid id is provided.

```
GET /api/v2/invoice/:id
```


Example:


```
GET /api/v2/invoice/123
```


### Update

Updates a specific invoice by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/invoice/:id
```


Example:


```
PUT /api/v2/invoice/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Invoice transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Invoice transaction.

This call returns the updated Invoice object.

### Delete

Deletes a specific invoice provided by id.

```
DELETE /api/v2/invoice/:id
```


Example:


```
DELETE /api/v2/invoice/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Item

Items are the most important pieces of data in SOS Inventory. They drive everything else in the system. Items can represent almost anything—they do not have to be things stored in inventory. An item is simply something you want to track in SOS Inventory. Examples include a product you sell, a service you provide, raw materials you use in manufacturing, and your overhead expenses.

### Object

#### Item object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this item has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`name`** *(string)*
  The name of this item. Must be unique within its category.


- **`fullname`** *(string)*
  The full name of this item, which is [category]:[item-name]. Note that categories can be arbitrarily deep, so this field may look like [category]:[category]:[item-name] and so on.


- **`description`** *(string)*
  Default description of this item.


- **`sku`** *(string)*
  Stockkeeping unit. A product identification code.


- **`barcode`** *(string)*
  The string of digits represented by the item's barcode.


- **`type`** *(string)*
  The kind of item. Must be one of the following: "Inventory Item", "Non-inventory", "Category", "Expense", "Assembly", "Kit", "Service", "Labor", "Overhead", or "Other".


- **`url`** *(string)*
  URL to a web page about this item.


- **`tags`** *(string)*
  Comma-separated list of tags for this item.


- **`notes`** *(string)*
  Any relevant notes for this item.


- **`purchaseDescription`** *(string)*
  The item description as it appears on purchasing documents.


- **`vendorPartNumber`** *(string)*
  Used if vendor's part number for the item differs from yours.


- **`customerPartNumber`** *(string)*
  Used if the item is sold only to a small number of customers who refer to it by a different part number than yours.


- **`vendor`** *(reference)*
  The company or individual from whom you purchase this item.


- **`bin`** *(reference)*
  Bin where this item is stored.


- **`warranty`** *(string)*
  Description of the warranty for this item.


- **`category`** *(reference)*
  Category to which this item belongs.


- **`class`** *(reference)*
  Class to which this item belongs.


- **`incomeAccount`** *(reference)*
  Account to which income from this item should be posted.


- **`cogsAccount`** *(reference)*
  Account to which the cost of this item should be posted when it is sold.


- **`assetAccount`** *(reference)*
  Account where this item is represented as an asset.


- **`expenseAccount`** *(reference)*
  Account to which the cost of this item should be posted when it is purchased.


- **`onhand`** *(decimal)*
  Quantity of this item currently in inventory.


- **`available`** *(decimal)*
  Quantity of this item available for sale.


- **`onSO`** *(decimal)*
  Quantity of this item on currently open sales orders.


- **`onSR`** *(decimal)*
  Quantity of this item on currently open sales receipts.


- **`rented`** *(decimal)*
  The quantity of this item currently rented to customers.


- **`onWO`** *(decimal)*
  Quantity of this item on currently open work orders.


- **`onPO`** *(decimal)*
  Quantity of this item on currently open purchase orders.


- **`onRMA`** *(decimal)*
  Quantity of this item on currently open return merchandise authorizations.


- **`reorderPoint`** *(decimal)*
  Inventory level at which this item should be reordered.


- **`maxStock`** *(decimal)*
  Maximum quantity of this item you wish to have on hand.


- **`leadTime`** *(integer)*
  Lead time (in days) to receive this product after ordering it.


- **`salesPrice`** *(decimal)*
  Calculated sales price based on if you are using markup pricing.  If you are not using markup pricing, this is the baseSalesPrice.


- **`baseSalesPrice`** *(decimal)*
  Non-markup sales price for this item.  This isn't needed if using markup pricing.


- **`markupPercent`** *(decimal)*
  The percentage to mark up the salesPrice from the purchaceCost or COGS if useMarkup is enabled.


- **`useMarkup`** *(boolean)*
  If true, use markupPercent to calculate salesPrice.  If false, use baseSalesPrice for salesPrice.


- **`minimumPrice`** *(decimal)*
  Minimum price at which you are willing to sell this item.


- **`purchaseCost`** *(decimal)*
  The purchase cost of this item, taking into account optional default vendor pricing and bill of materials cost.


- **`basePurchaseCost`** *(decimal)*
  The purchase cost on the item record.


- **`costBasis`** *(decimal)*
  The total actual value for the current stock of an item.


- **`weight`** *(decimal)*
  Self-explanatory.


- **`volume`** *(decimal)*
  Self-explanatory.


- **`weightunit`** *(string)*
  Can be either "lb", "oz", "kg", or "g".


- **`volumeunit`** *(string)*
  Must be "cbm" (cubic meters).


- **`sublevel`** *(integer)*
  The number of levels between this item and the highest-level item.


- **`taxable`** *(boolean)*
  True if item is taxable, false if not.


- **`salesTaxCode`** *(reference)*
  Default sales tax code. Non-US users only.


- **`purchaseTaxCode`** *(reference)*
  Default purchase tax code. Non-US users only.


- **`willSync`** *(boolean)*
  True if item should be synced with an external accounting system, false if not.


- **`updateShopify`** *(boolean)*
  True if item updates should be synced back to Shopify, if the account is connected to Shopify.


- **`updateBigCommerce`** *(boolean)*
  True if item updates should be synced back to Big Commerce, if the account is connected to Big Commerce.


- **`alwaysShippable`** *(boolean)*
  True if item should be shown on shipments, regardless of item type. False if not.


- **`hasImage`** *(boolean)*
  True if item a product image is available for this item, false if not.


- **`serialTracking`** *(boolean)*
  True if serial numbers will be tracked for this item, false if not.


- **`lotTracking`** *(boolean)*
  True if lot numbers will be tracked for this item, false if not.


- **`archived`** *(boolean)*
  True if item has been archived, false if not.


- **`showOnSalesForms`** *(boolean)*
  True if item should show on sales forms, false if not.


- **`showOnPurchasingForms`** *(boolean)*
  True if item should show on purchasing forms, false if not.


- **`showOnManufacturingForms`** *(boolean)*
  True if item should show on manufacturing forms, false if not.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this item, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this item, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`commissionRate`** *(decimal)*
  Specifies the commission percentage that a sales representative will receive for the sale of the item.


- **`commissionAmount`** *(decimal)*
  Specifies the monetary amount per unit sold that a sales representative will receive as a commission.


- **`commissionExempt`** *(boolean)*
  True if item should be exempt from commission, false if not.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`uoms`** *(array of item units of measure)*
  The list of units of measure that can be used with this item.


- **`priceTiers`** *(array of price tiers)*
  The list of price tiers used for pricing this item.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`imageAsBase64String`** *(string)*
  Binary image of this item, encoded as a Base64 string.  This is only populated on a Read call, not on Query calls.


- **`imageChanged`** *(boolean)*
  True if a new item image is being sent with this create or update transaction. False if not.


#### Item line item object
- **`lineId`** *(integer)*
  Unique identifier for this record.


- **`lineNumber`** *(integer)*
  The line number for this line on the BOM.


- **`componentItem`** *(reference)*
  A reference to the item for this line on the BOM.


- **`description`** *(string)*
  Default description of this item.

The item description.

- **`quantity`** *(integer)*
  The quantity of this item on the BOM.


- **`cost`** *(decimal)*
  The cost for this component item.


- **`total`** *(decimal)*
  The component item total.


- **`uomSetId`** *(decimal)*
  The UOM set id for this line on the BOM.


- **`typeOfItem`** *(string)*
  The kind of item. Must be one of the following: "Inventory Item", "Non-inventory", "Category", "Expense", "Assembly", "Kit", "Service", "Labor", "Overhead", or "Other".


- **`baseWeight`** *(decimal)*
  The base weight for this item


- **`weight`** *(decimal)*
  Self-explanatory.

The weight of this item.

- **`weightunit`** *(string)*
  Can be either "lb", "oz", "kg", or "g".

The unit for the weight value.

- **`baseVolume`** *(decimal)*
  The base volume for this item


- **`volume`** *(decimal)*
  Self-explanatory.

The volume of this item.

- **`volumeunit`** *(string)*
  Must be "cbm" (cubic meters).

The unit for the volume value.

- **`notes`** *(string)*
  Any relevant notes for this item.

The note for this line on the BOM.

**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "name": "Widget14",
    "fullname": '1/4" solid aluminum widget',
    "description": "Widget used in capacitor assemblies",
    "sku": "4878932",
    "barcode": "811234000007",
    "type": "Inventory Item",
    "url": "https://www.mycompany.com/products/4878932",
    "tags": "Aluminum, Non-returnable",
    "notes": "Transportation customers only",
    "purchaseDescription": '1/4" solid aluminum widget',
    "vendorPartNumber": "WID14905",
    "customerPartNumber": null,
    "vendor": {
      "id": 23,
      "name": "Widget Master"
    },
    "bin": { id: 2, name: "A19" },
    "warranty": "Standard",
    "category": {
      "id": 8,
      "name": "Machine parts"
    },
    "class": {
      "id": 17,
      "name": "Industrial"
    },
    "incomeAccount": {
      "id": 20,
      "name": "Product Sales"
    },
    "cogsAccount": {
      "id": 4,
      "name": "Cost of Sales"
    },
    "assetAccount": {
      "id": 21,
      "name": "Inventory"
    },
    "expenseAccount": null,
    "onhand": 11.00000,
    "available": 6.00000,
    "onSO": 5.00000,
    "onSR": 0.00000,
    "rented": 0.00000,
    "onWO": -5.00000,
    "onPO": 0.00000,
    "onRMA": 0.00000,
    "reorderPoint": 0.00000,
    "maxStock": 1200.00000,
    "leadTime": 7,
    "salesPrice": 24.30000,
    "baseSalesPrice": 24.3000,
    "markupPercent": null,
    "useMarkup": false,
    "minimumPrice": 21.00000,
    "purchaseCost": 11.61000,
    "basePurchaseCost": 11.61000,
    "costBasis": 11.71000,
    "weight": 2.51100,
    "volume": 0.10800,
    "weightunit": "oz",
    "volumeunit": "cbm",
    "sublevel": null,
    "taxable": true,
    "salesTaxCode": { 
      "id": 2, 
      "name": "Sales Tax" 
    },
    "purchaseTaxCode": { 
      "id": 4, 
      "name": "Purchase Tax" 
    },
    "willSync": true,
    "updateShopify": false,
    "updateBigCommerce": false,
    "alwaysShippable": false,
    "hasImage": false,
    "serialTracking": false,
    "lotTracking": false,
    "archived": false,
    "showOnSalesForms": true,
    "showOnPurchasingForms": true,
    "showOnManufacturingForms": true,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "customFields": [
      {
        "id": 5,
        "name": "available in colors",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 23,
        "name": "color",
        "value": "green",
        "dataType": "List"
      },
      "uoms": [
        {
          "uom": {
            "id": 5,
            "name": "box"
          },
          "conversion": 3.00000,
          "isBase": false,
          "salesPrice": null,
          "purchaseCost": 140.00000
        },
        {
          "uom": {
            "id": 1,
            "name": "Ea"
          },
          "conversion": 1.0,
          "isBase": true,
          "salesPrice": null,
          "purchaseCost": 45.00000
        }
      ],
      "priceTiers": [
        {
          "priceTier": {
            "id": 35,
            "name": "$1 Discount"
          },
          "price": 50.00000,
          "quantity": 10.00000,
          "percentDiscount": 0.00000
        }
      ],
      "summaryOnly": false,
      "imageAsBase64String": null,
      "imageChanged": false,
  }
```


### Create

Creates a new item.

```
POST /api/v2/item
```


The post body should include the required fields of the item object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the item object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Vendor) cannot be created in this Create Item transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Item transaction.

Initial inventory can be provided when creating a new item. This is done by providing information in the fields below as part of the POST request. On submission an adjustment will be created for this item with the provided information.
initialQuantity: 15,
initialQuantityDate: "2021-05-20T10:00:00",
initialValue: 20.00,
initialLocation: {name: "location name"},

A successful call returns the newly created item.

### Query

Returns a list of item objects.

```
GET /api/v2/item
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of item objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/item?start=101&maxresults=100&sku=409382304&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the item will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: fullName, description, notes, barcode, sku, vendorPartNumber, or tags.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`sku`** *(string)*
  Search for a single SKU.


- **`tags`** *(string)*
  Returns records that match the provided comma separated list of tags.


- **`type`** *(string)*
  Returns records that match the provided item type.


- **`ids`** *(array of integers)*
  Filters the results by a list of item ids. Example: ids=1,2,3


- **`location`** *(string)*
  Filters items according to the name of the location. This will also cause the inventory quantity values to reflect the totals at this location.


- **`category`** *(string)*
  Filters items according to the category name.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single item object if a valid id is provided.

```
GET /api/v2/item/:id
```


Example:


```
GET /api/v2/item/123
```


**Arguments**


Query parameters can be used as follows. All parameters are optional.

- **`location`** *(string)*
  The location filter will reflect the inventory quantity values for the provided location.


### Update

Updates a specific item by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/item/:id
```


Example:


```
PUT /api/v2/item/123
```


Note that new referenced records (Vendor) cannot be created in this Create Item transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Item transaction.

This call returns the updated Item object.

### Delete

Deletes a specific item provided by id.

```
DELETE /api/v2/item/:id
```


Example:


```
DELETE /api/v2/item/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).

### Other

BOM query

This returns an array of the Bill of Material for an item, if the item is an assembly or kit.

This is currently in Beta and could change in the future.

```
GET /api/v2/item/:id/bom
```


Example:


```
GET /api/v2/item/123/bom
```


**Attributes**


item
reference

The item this BOM data represents.

lines
array of BOM line items

The lines for this BOM. See object structure below.

#### BOM line item object
lineId
integer

Unique identifier for this record.

lineNumber
integer

The line number for this line on the BOM.

componentItem
reference

A reference to the item for this line on the BOM.

- **`description`** *(string)*
  The item description.


quantity
integer

The quantity of this item on the BOM.

cost
decimal

The cost for this component item.

total
decimal

The component item total.

uomSetId
decimal

The UOM set id for this line on the BOM.

- **`typeOfItem`** *(string)*
  The kind of item. Must be one of the following: "Inventory Item", "Non-inventory", "Category", "Expense", "Assembly", "Kit", "Service", "Labor", "Overhead", or "Other".


baseWeight
decimal

The base weight for this item

weight
decimal

The weight of this item.

weightunit
string

The unit for the weight value.

baseVolume
decimal

The base volume for this item

volume
decimal

The volume of this item.

volumeunit
string

The unit for the volume value.

- **`notes`** *(string)*
  The note for this line on the BOM.


**Example JSON**

```json
{
  "data": {
    "item": 
      {
        "id": 851,
        "name": "Widget"
      },
    "lines": [
      {
        "id": 12,
        "lineNumber": 1,
        "componentItem": {
          "id": 123,
          "name": "widget-1"
        },
        "quantity": 1.00000,
        "cost": 14.00000,
        "total": 14.0000000000,
        "uomSetId": 0,
        "typeOfItem": "Inventory Item",
        "baseWeight": 0.00000,
        "weight": 5.0000000000,
        "weightUnit": "lb",
        "baseVolume": 0.00000,
        "volume": 3.0000000000,
        "volumeUnit": "cbm",
        "notes": null
      },
      {
        "id": 13,
        "lineNumber": 2,
        "componentItem": {
          "id": 234,
          "name": "widget-2"
        },
        "quantity": 3.00000,
        "cost": 5.00000,
        "total": 5.0000000000,
        "uomSetId": 0,
        "typeOfItem": "Inventory Item",
        "baseWeight": 1.00000,
        "weight": 1.0000000000,
        "weightUnit": "lb",
        "baseVolume": 1.00000,
        "volume": 1.0000000000,
        "volumeUnit": "cbm",
        "notes": "Bom line note"
      }
    ], 
  },
  "status": "ok",
  "message": ""
}
```


---

## Item Receipt

Items are received into inventory by creating item receipts.

### Object

#### Item Receipt object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this item receipt has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a item receipt, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`vendor`** *(reference)*
  Vendor from which these items were received.


- **`location`** *(reference)*
  Location where these items were received.


- **`terms`** *(reference)*
  Payment terms.


- **`department`** *(reference)*
  Department for this transaction.


- **`currency`** *(reference)*
  Currency used for transaction if multicurrency is enabled.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this item receipt.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`vendorMessage`** *(string)*
  Vendor message field.


- **`comment`** *(string)*
  Comment field about transaction. For in-house use.


- **`vendorNotes`** *(string)*
  Vendor notes field. For in-house use.


- **`payment`** *(string)*
  Method used to pay for these items. Must be one of "None", "Bill", "CashPurchase", "Check", "CreditCardCharge".


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subTotal`** *(decimal)*
  Subtotal for transaction.


- **`total`** *(decimal)*
  Transaction total.


- **`overhead`** *(decimal)*
  Applies a specified percentage of overhead to each item.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`autoSerialLots`** *(boolean)*
  Set to true to generate serial or lot numbers automatically when receiving such items.


- **`lines`** *(array of item receipt line items)*
  The lines for the item receipt.  See object structure below.


#### Item Receipt line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this item receipt item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`vendorPartNumber`** *(string)*
  Self-explanatory.


- **`class`** *(reference)*
  The class for this line item.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`customer`** *(reference)*
  The customer this line item is targeted for, if any.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this item receipt.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this line item.


- **`weight`** *(decimal)*
  The weight of this line item.


- **`volume`** *(decimal)*
  The volume of this line item.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitprice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The purchase amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`received`** *(decimal)*
  The quantity of this line item that was received.


- **`uom`** *(reference)*
  The unit of measure for this line item.


- **`bin`** *(reference)*
  The bin to which this line item is assigned.


- **`serials`** *(array of references)*
  The serial number(s) assigned to an item.


- **`lot`** *(reference)*
  The lot to which this line item is assigned.


- **`lotExpiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The date this lot expires.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "IR-12345",
    "date": "2019-05-08T09:13:00",
    "vendor": {
      "id": 23,
      "name": "ABC Plastics"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "terms": {
      "id": 11,
      "name": "NET 30"
    },
    "department": null,
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "linkedTransaction": null,
    "exchangeRate": 1,
    "vendorMessage": null,
    "comment": null,
    "vendorNotes": "",
    "payment": "Bill",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Our-Acct-No",
        "value": "ABC84729",
        "dataType": "String"
      }
    ],
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "total": 12,
    "overhead": 0.00000,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "autoSerialLots": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "vendorPartNumber": null,
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "received": 0,
        "uom": {
          "id": 1,
          "name": "each"
        },
        "bin": null,
        "lot": {
          "id": 17,
          "name": "B24XP9381"
        },
        "lotExpiration": null,
        "serials": [
          {
            "id": 837,
            "name": "48147G489"
          },
          {
            "id": 845,
            "name": "48147G498"
          }
        ]
      }
    ],
    "otherCosts": [
      {
        "id": 128,
        "lineNumber": 1,
        "item": {
          "id": 1679,
          "name": "TestLead"
        },
        "vendor": {
          "id": 94,
          "name": "Horizon (2)"
        },
        "class": {
          "id": 8,
          "name": "No Class"
        },
        "amount": 2.10000,
        "bill": true
      }
    ]
  }
```


### Create

Creates a new item receipt.

```
POST /api/v2/itemreceipt
```


The post body should include the required fields of the item receipt object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the item receipt object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Vendor, Item) cannot be created in this Create Item Receipt transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Item Receipt transaction.

A successful call returns the newly created item receipt.

### Query

Returns a list of item receipt objects.

```
GET /api/v2/itemreceipt
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of item receipt objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/itemreceipt?start=101&maxresults=100&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, vendor name, or location name


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single item receipt object if a valid id is provided.

```
GET /api/v2/itemreceipt/:id
```


Example:


```
GET /api/v2/itemreceipt/123
```


### Update

Updates a specific item receipt by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/itemreceipt/:id
```


Example:


```
PUT /api/v2/itemreceipt/123
```


Note that new referenced records (Vendor, Item) cannot be created in this Create Item Receipt transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Item Receipt transaction.

This call returns the updated ItemReceipt object.

### Delete

Deletes a specific item receipt provided by id.

```
DELETE /api/v2/itemreceipt/:id
```


Example:


```
DELETE /api/v2/itemreceipt/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Job

Jobs, available on the Pro Plan of SOS Inventory, provide a convenient way to organize groups of transactions. Each job--and even each stage of a job--can have its own profit-and-loss statement, showing precisely how much money was made or lost on a given set of transactions.

### Object

#### Job object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`name`** *(string)*
  The name for this job.


- **`number`** *(string)*
  The job number for this record. If you wish to use the automatic numbering capability on the creation of a job, pass the string “auto”.


- **`description`** *(string)*
  The description for this job.


- **`closed`** *(boolean)*
  True if the job is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`customer`** *(reference)*
  Customer for this job.


- **`address`** *(address type)*
  The customer’s shipping address for this job.


- **`workcenters`** *(array of workcenters)*
  The list of work centers for this job.  The sequence indicates the order the job moves through the work centers. If creating a job, the Finished Goods work center will always be added as the last work center for you.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


**Example JSON**

```json
{ 
  "id":123,
  "syncToken":0,
  "starred":0,
  "name":"job 1",
  "number":"988",
  "description":"Job for sales order 123",
  "closed":false,
  "archived":false,
  "customer":{ 
    "id":64,
    "name":"Joe Smith"
  },
  "address":{ 
    "line1":"222 Main St",
    "line2":null,
    "line3":null,
    "line4":null,
    "line5":null,
    "city":"Washington",
    "stateProvince":"DC",
    "postalCode":"55555",
    "country":null
  },
  "workcenters":[ 
    { 
      "sequence":10,
      "workcenter":{ 
        "id":2,
        "name":"Procurement"
      }
    },
    { 
      "sequence":20,
      "workcenter":{ 
        "id":7,
        "name":"Inbound"
      }
    },
    { 
      "sequence":30,
      "workcenter":{ 
        "id":8,
        "name":"Measure"
      }
    },
    { 
      "sequence":40,
      "workcenter":{ 
        "id":9,
        "name":"Cut"
      }
    },
    { 
      "sequence":50,
      "workcenter":{ 
        "id":10,
        "name":"Punch"
      }
    },
    { 
      "sequence":60,
      "workcenter":{ 
        "id":1,
        "name":"Finished Goods"
      }
    }
  ],
  "customFields":[ 
    { 
      "id":5,
      "name":"Checkbox",
      "value":"false",
      "dataType":"Boolean"
    }
  ],
}
```


### Create

Creates a new job.

```
POST /api/v2/job
```


The post body should include the required fields of the job object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the job object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer) cannot be created in this Create Job transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Job transaction.

A successful call returns the newly created job.

### Query

Returns a list of job objects.

```
GET /api/v2/job
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of job objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/job?start=101&maxresults=100&status=open&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, description, name, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


status
string: open/closed

Filters the result by whether the transaction is open or closed.

- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single job object if a valid id is provided.

```
GET /api/v2/job/:id
```


Example:


```
GET /api/v2/job/123
```


### Update

Updates a specific job by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/job/:id
```


Example:


```
PUT /api/v2/job/123
```


Note that new referenced records (Customer) cannot be created in this Create Job transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Job transaction.

This call returns the updated Job object.

### Delete

Deletes a specific job provided by id.

```
DELETE /api/v2/job/:id
```


Example:


```
DELETE /api/v2/job/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Lot

Lot tracking is used to track batches or groups of a specific item.

### Object

#### Lot object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The lot identifier.


- **`item`** *(reference)*
  The item associated with this lot.


- **`description`** *(string)*
  Description of this lot.


- **`expiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  True if lot has expired, false if not.


- **`recalled`** *(boolean)*
  True if lot has been recalled, false if not.


- **`expired`** *(boolean)*
  Has this lot expired?


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`onhand`** *(decimal)*
  Quantity of this lot currently in inventory.


- **`available`** *(decimal)*
  Quantity of this lot currently available for sale.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


**Example JSON**

```json
{ 
  "id":123,
  "syncToken":0,
  "starred":0,
  "number":"988CP2382019",
  "item": { 
    "id": 64,
    "name": 'Widget, 1/4"'
  },
  "description":"Lot for Widgets",
  "expiration": "2020-05-08T09:13:00",
  "recalled": false,
  "expired": false,
  "customFields":[ 
    { 
      "id":5,
      "name":"Checkbox",
      "value":"false",
      "dataType":"Boolean"
    }
  ],
  "onhand": 15.00000,
  "available": 20.00000,
  "summaryOnly": false,
}
```


### Create

Creates a new lot.

```
POST /api/v2/lot
```


The post body should include the required fields of the lot object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the lot object or for the line items, as these ids will be assigned by the system.

A successful call returns the newly created lot.

### Query

Returns a list of lot objects.

```
GET /api/v2/lot
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of lot objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/lot?start=101&maxresults=100&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, description, or item name.


status
string: expired/recalled/notexpirednotrecalled

Filters results by whether the transaction is expired or recalled.

- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`location`** *(string)*
  This parameter will cause the inventory quantity values to reflect the lot totals at this location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single lot object if a valid id is provided.

```
GET /api/v2/lot/:id
```


Example:


```
GET /api/v2/lot/123
```


### Update

Updates a specific lot by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/lot/:id
```


Example:


```
PUT /api/v2/lot/123
```


This call returns the updated Lot object.

### Delete

Deletes a specific lot provided by id.

```
DELETE /api/v2/lot/:id
```


Example:


```
DELETE /api/v2/lot/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Pick Ticket

A pick ticket gives instructions to your warehouse to pull certain items, quantities, serial numbers, lot numbers, etc. Pick tickets do NOT remove items from inventory.

### Object

#### Pick Ticket object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a pick ticket, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction is assigned.


- **`shippingMethod`** *(reference)*
  Shipping method for this transaction.


- **`trackingNumber`** *(string)*
  Shipping carrier's tracking number.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this pick ticket.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`pickBy`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date by which this order should be picked.


- **`total`** *(decimal)*
  Transaction total.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of line items)*
  The lines for the pick ticket.  See object structure below.


#### Pick Ticket line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the pick ticket transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this item for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`lot`** *(reference)*
  The lot used for this line item.


- **`bin`** *(reference)*
  The bin used for this line item.


- **`serials`** *(array of references)*
  Serial number references for this line item.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "EST-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "location": {
        "id": 10,
        "name": "Warehouse West"
    },
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "priority": {
      "id": 4,
      "name": "A"
    },
    "assignedToUser": {
      "id": 38,
      "name": "Jeri Sheff"
    },
    "shippingMethod": {
      "id": 7,
      "name": "UPS Ground"
    },
    "trackingNumber": "F84FSOI2O3FJV90012S",
    "linkedTransaction": null,
    "comment": "Pricing per unit",
    "customerNotes": "lead time test",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "pickBy": "2019-06-17T00:00:00",
    "total": 12,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": {
          "id": 51,
          "name": "A62"
        },
        "workcenter": {
          "id": 10,
          "name": "Punch"
        },
        "tax": {
          "taxable": true,
          "taxCode": {
            "id": 1,
            "name": "TAX"
          },
        },
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12.00000,
        "amount": 12.00000,
        "cost": 1.00000,
        "margin": 1100.00000,
        "listprice": 0.00000,
        "percentdiscount": 0.00000
      }
    ]
  }
```


### Create

Creates a new pick ticket.

```
POST /api/v2/pickticket
```


The post body should include the required fields of the pick ticket object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the pick ticket object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Pick Ticket transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Pick Ticket transaction.

A successful call returns the newly created pick ticket.

### Query

Returns a list of pick ticket objects.

```
GET /api/v2/pickticket
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of pick ticket objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/pickticket?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&channel=catalog&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the pick ticket will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, customer name, or location name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`channel`** *(string)*
  The name of a channel to filter the transactions.


status
string: open/closed

This will filter the results by closed or open status.

- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single pick ticket object if a valid id is provided.

```
GET /api/v2/pickticket/:id
```


Example:


```
GET /api/v2/pickticket/123
```


### Update

Updates a specific pick ticket by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/pickticket/:id
```


Example:


```
PUT /api/v2/pickticket/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Pick Ticket transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Pick Ticket transaction.

This call returns the updated PickTicket object.

### Delete

Deletes a specific pick ticket provided by id.

```
DELETE /api/v2/pickticket/:id
```


Example:


```
DELETE /api/v2/pickticket/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Process

Processes in SOS Inventory can have an unlimited number of inputs and outputs. This gives you the flexibility to handle not only simple manufacturing (multiple inputs into one output) but also disassembly (where one input produces many outputs) and processes with by-products (multiple inputs into multiple outputs).

### Object

#### Process object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The process number for this record.  If you wish to use the automatic numbering capability  on creation of an process, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`startDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Start date for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`department`** *(reference)*
  The department for this transaction.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`comment`** *(string)*
  Comment field about transaction. For in-house use.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`total`** *(number)*
  Total inputs on this process.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`** *(boolean)*
  Reserved for future use.


- **`template`** *(reference)*
  The template used to create this transaction.  The API currently does not support creating a transaction from a template.


- **`multiplier`** *(decimal)*
  The multiplier factor used to modify this transaction.  Setting this value does not change anything on this transaction. It is used only as a reference for the multiplier used.


- **`outputs`** *(array of manufacturing line items)*
  The output line for this process. See object structure below.


- **`inputs`** *(array of manufacturing line items)*
  The input lines for this process. See object structure below.


#### Process line item object
- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.

The unique identifier for this process line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the process transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`worker`** *(reference)*
  The worker assigned to this line.


- **`tax`** *(tax information object)*
  Unused.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`notes`** *(string)*
  Unused.


- **`quantity`** *(decimal)*
  The quantity for this line.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`waste`** *(boolean)*
  True if this process produces waste, false if not.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  The bin used for this item process.


- **`lot`** *(reference)*
  The lot used for this item process.


- **`serials`** *(array of references)*
  The serial numbers used for this item process.


**Example JSON**

```json
{ 
  "id":123,
  "starred":0,
  "syncToken":0,
  "number":"1001",
  "date":"2019-10-02T17:27:00",
  "startDate":"",
  "location":{ 
    "id":1,
    "name":"Texas"
  },
  "job":null,
  "workcenter":{ 
    "id":1,
    "name":"Finished Goods"
  },
  "department":null,
  "linkedTransaction":null,
  "comment":"",
  "customFields":[ 
    { 
      "id":5,
      "name":"Checkbox",
      "value":"false",
      "dataType":"Boolean"
    }
  ],
  "total":0.0,
  "archived":false,
  "summaryOnly":false,
  "hasSignature":false,
  "template":null,
  "multiplier":null,
  "outputs":[ 
    { 
      "id":453,
      "lineNumber":1,
      "item":{ 
        "id":1174,
        "name":"widget"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":"",
      "notes":"",
      "quantity":1.00000,
      "weight":10.0000000000,
      "volume":7.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":null,
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[]
    }
  ],
  "inputs":[ 
    { 
      "id":530,
      "lineNumber":1,
      "item":{ 
        "id":1179,
        "name":"Input 1"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":null,
      "notes":"",
      "quantity":1.00000,
      "weight":0.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":null,
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[]
    },
    { 
      "id":531,
      "lineNumber":2,
      "item":{ 
        "id":1180,
        "name":"Input 2"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "worker":null,
      "tax":null,
      "linkedTransaction":null,
      "description":null,
      "notes":"",
      "quantity":1.00000,
      "weight":0.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "waste":false,
      "uom":null,
      "bin":null,
      "lot":null,
      "lotExpiration":null,
      "serials":[ ]
    }
  ]
}
```


### Create

Creates a new process.

```
POST /api/v2/process
```


The post body should include the required fields of the process object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the process object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Item) cannot be created in this Create Process transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Process transaction.

A successful call returns the newly created process.

### Query

Returns a list of process objects.

```
GET /api/v2/process
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of process objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/process?start=101&maxresults=100&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, location name, or process name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single process object if a valid id is provided.

```
GET /api/v2/process/:id
```


Example:


```
GET /api/v2/process/123
```


### Update

Updates a specific process by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/process/:id
```


Example:


```
PUT /api/v2/process/123
```


Note that new referenced records (Item) cannot be created in this Create Process transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Process transaction.

This call returns the updated Process object.

### Delete

Deletes a specific process provided by id.

```
DELETE /api/v2/process/:id
```


Example:


```
DELETE /api/v2/process/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Purchase Order

A purchase order is a document requesting that a vendor provide a good or service in exchange for payment.

### Object

#### Purchase Order object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this item receipt has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a item receipt, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`vendor`** *(reference)*
  Vendor from which these items were received.


- **`location`** *(reference)*
  Location where these items were stored.


- **`billing`** *(transaction address)*
  The vendor's billing address.


- **`shipping`** *(transaction address)*
  The address to which the items should be shipped.


- **`terms`** *(reference)*
  Payment terms.


- **`department`** *(reference)*
  Department for this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction has been assigned.


- **`currency`** *(reference)*
  Currency used for transaction, if multicurrency is enabled.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`shippingMethod`** *(reference)*
  Shipping method for transaction.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this purchase order. Must be an estimate transaction.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`vendorMessage`** *(string)*
  Vendor message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the vendor.


- **`vendorNotes`** *(string)*
  Vendor notes field. For in-house use.


- **`expectedDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Anticipated date for receiving these items.


- **`expectedShip`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Anticipated items’ ship date from vendor.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subTotal`** *(decimal)*
  Subtotal for transaction.


- **`taxAmount`** *(decimal)*
  Tax on this order.


- **`total`** *(decimal)*
  Transaction total.


- **`dropShip`** *(boolean)*
  True if order is to be drop shipped to a customer, false if not.


- **`blanketPO`** *(boolean)*
  True if transaction is a blanket purchase order, false if not.


- **`contractManufacturing`** *(boolean)*
  True if order is for contract manufacturing, false if not.


- **`confirmed`** *(boolean)*
  True if purchase order has been confirmed with the vendor, false if not.


- **`closed`** *(boolean)*
  True if order is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`pendingApproval`** *(boolean)*
  True if purchase order is awaiting approval, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this purchase order, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this purchase order, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`lines`** *(array of purchase order line items)*
  The lines for the purchase order.  See object structure below.


#### Purchase Order line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this purchase order line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the purchase order transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`vendorPartNumber`** *(string)*
  Self-explanatory.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`customer`** *(reference)*
  The customer this line item is targeted for, if any.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this purchase order. Must be an estimate transaction.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The per-unit purchase cost for the item.


- **`amount`** *(decimal)*
  The purchase amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`received`** *(decimal)*
  The quantity of this line item that was received.


- **`uom`** *(reference)*
  The unit of measure for this line item.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`lotExpiration`**
  Unused


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "IR-12345",
    "date": "2019-05-08T09:13:00",
    "vendor": {
      "id": 23,
      "name": "ABC Plastics"
    },
    "customer": {
      "id": 25,
      "name": "Morrison Machinery"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "terms": {
      "id": 11,
      "name": "NET 30"
    },
    "department": null,
    "assignedToUser": null,
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "shippingMethod": {
      "id": 11,
      "name": "FedEx"
    },
    "trackingNumber": "GVZ382398GF899S2",
    "linkedTransaction": null,
    "exchangeRate": 1,
    "vendorMessage": null,
    "comment": null,
    "vendorNotes": "",
    "expectedDate": "2019-06-08T09:13:00",
    "expectedShip": "2019-05-31T09:13:00",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Our-Acct-No",
        "value": "ABC84729",
        "dataType": "String"
      }
    ],
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "taxAmount": 0.00000,
    "total": 12,
    "dropShip": false,
    "blanketPO": false,
    "contractManufacturing": true,
    "confirmed": true,
    "closed": false,
    "archived": false,
    "pendingApproval": true,
    "summaryOnly": false,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "vendorPartNumber": null,
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": {
            "id": 3,
            "name": "NON"
          }
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "received": 0,
        "uom": {
          "id": 1,
          "name": "each"
        },
        "bin": null,
        "lot": {
          "id": 17,
          "name": "B24XP9381"
        },
        "lotExpiration": null,
        "serials": [
          {
            "id": 837,
            "name": "48147G489"
          },
          {
            "id": 845,
            "name": "48147G498"
          }
        ]
      }
    ],
  }
```


### Create

Creates a new purchase order.

```
POST /api/v2/purchaseorder
```


The post body should include the required fields of the purchase order object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the purchase order object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Vendor, Item) cannot be created in this Create Purchase Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Purchase Order transaction.

A successful call returns the newly created purchase order.

### Query

Returns a list of purchase order objects.

```
GET /api/v2/purchaseorder
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of purchase order objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/purchaseorder?start=101&maxresults=100&status=open&from=2019-05-01T00:00:00&to=2019-05-31T00:59:59&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


status
string: open/closed

Filters results by whether transaction is open or closed.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, vendor name, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single purchase order object if a valid id is provided.

```
GET /api/v2/purchaseorder/:id
```


Example:


```
GET /api/v2/purchaseorder/123
```


### Update

Updates a specific purchase order by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/purchaseorder/:id
```


Example:


```
PUT /api/v2/purchaseorder/123
```


Note that new referenced records (Vendor, Item) cannot be created in this Create Purchase Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Purchase Order transaction.

This call returns the updated PurchaseOrder object.

### Delete

Deletes a specific purchase order provided by id.

```
DELETE /api/v2/purchaseorder/:id
```


Example:


```
DELETE /api/v2/purchaseorder/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Rental

Rental transactions record the renting of an inventory item by a customer.

### Object

#### Rental object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a sales order, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`createCustomerIfNotFound`** *(boolean)*
  If true, and the customer is not found, this option will create a new customer record. Only valid on POST.


- **`fromLocation`** *(reference)*
  The name of the originating location.


- **`toLocation`** *(reference)*
  The name of the return destination.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`terms`** *(reference)*
  Payment terms.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User this transaction is assigned to.


- **`orderStage`** *(reference)*
  The order stage of this transaction.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`currency`** *(reference)*
  Currency used for transaction if multicurrency is enabled


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this rental.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`statusMessage`** *(string)*
  Status message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`customerPO`** *(string)*
  Customer purchase order field.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subtotal`** *(decimal)*
  Subtotal for transaction.


- **`discountPercent`** *(decimal)*
  Discount percentage field.


- **`discountAmount`** *(decimal)*
  Discount amount field.


- **`taxPercent`** *(decimal)*
  Tax percentage field.


- **`taxAmount`** *(decimal)*
  Tax amount field.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`total`** *(decimal)*
  Transaction total.


- **`discountTaxable`** *(boolean)*
  True if discount is taxable, false if not.


- **`shippingTaxable`** *(boolean)*
  True if shipping is taxable, false if not.


- **`dropship`** *(boolean)*
  True if order is to be drop shipped, false if not.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`statusLink`** *(string)*
  Link to OrderFacts page for this transaction, if enabled.


- **`lines`** *(array of rental line items)*
  The lines for the rental.  See object structure below.


#### Rental line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this rental line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the rental transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this rental.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The rental amount for this line. The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  the number of items invoiced on this line


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The discount percentage applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Bin from which this item was shipped.


- **`lot`** *(reference)*
  Lot for this line item.


- **`serials`** *(array of references)*
  Serial numbers for this line item.


- **`toBin`** *(reference)*
  Bin to which this item was returned.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Bob's Bikes"
    },
    "fromLocation": {
      "id": 1,
      "name": "Warehouse"
    },
    "toLocation": {
      "id": 6,
      "name": "Out for Rental"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "linkedTransaction": null,
    "customerMessage": null,
    "comment": null,
    "customerNotes": "",
    "total": 12.0,
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "closed": true,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": {
          "id": 19,
          "name": "Class 1"
        },
        "job": {
          "id": 54,
          "name": "2018-1834"
        },
        "workcenter": {
          "id": 13,
          "name": "Final Inspection"
        },
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1.00000,
        "weight": 12.0000000000,
        "volume": 12.0000000000,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12.00000,
        "amount": 12.00000,
        "altAmount": 0,
        "picked": 0.00000,
        "shipped": 1.00000,
        "invoiced": 1.00000,
        "produced": 0,
        "returned": 0,
        "cost": 1.00000,
        "margin": 0.11000,
        "listprice": 20.00000,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": [],
        "toBin": null
      }
    ]
  }
```


### Create

Creates a new rental.

```
POST /api/v2/rental
```


The post body should include the required fields of the rental object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the rental object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Rental transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Rental transaction.

A successful call returns the newly created rental.

### Query

Returns a list of rental objects.

```
GET /api/v2/rental
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of rental objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/rental?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&fromLocation=warehouse&toLocation=Out%20for%20Rental&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


status
string: open/closed

Filters results by whether the transaction is open or closed.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`fromLocation`** *(string)*
  Filters rental records according to the name of the originating location.


- **`toLocation`** *(string)*
  Filters rental records according to the name of the destination location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single rental object if a valid id is provided.

```
GET /api/v2/rental/:id
```


Example:


```
GET /api/v2/rental/123
```


### Update

Updates a specific rental by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/rental/:id
```


Example:


```
PUT /api/v2/rental/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Rental transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Rental transaction.

This call returns the updated Rental object.

### Delete

Deletes a specific rental provided by id.

```
DELETE /api/v2/rental/:id
```


Example:


```
DELETE /api/v2/rental/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Rental Return

Rental return transactions record the return of items previously rented by a customer and documented using a rental transaction.

### Object

#### Rental Return object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a sales order, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`fromLocation`** *(reference)*
  Location from which these items were shipped.


- **`toLocation`** *(reference)*
  The location of the return destination.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`shippingMethod`** *(reference)*
  Shipping method for transaction.


- **`trackingNumber`** *(string)*
  Shipping carrier's tracking number.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this rental return.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`total`** *(decimal)*
  Transaction total.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of rental return line items)*
  The line items for this rental return. See object structure below.


#### Rental Return line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this rental return.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this item for this line.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitprice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The rental amount for this line. The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  the number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The discount percentage applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Bin from which this item was returned.


- **`lot`** *(reference)*
  Lot for this line item.


- **`serials`** *(array of references)*
  Serial numbers for this line item.


- **`toBin`** *(reference)*
  Bin to which this item was returned.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Bob's Bikes"
    },
    "fromLocation": {
      "id": 1,
      "name": "Out for Rental"
    },
    "toLocation": {
      "id": 6,
      "name": "Warehouse 7"
    },
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "shippingMethod": {
      "id": 3,
      "name": "UPS"
    },
    "trackingNumber": "VMS23093093AZ",
    "linkedTransaction": null,
    "customerMessage": null,
    "comment": null,
    "customerNotes": "",
    "total": 12.0,
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": {
          "id": 19,
          "name": "Class 1"
        },
        "job": {
          "id": 54,
          "name": "2018-1834"
        },
        "workcenter": {
          "id": 13,
          "name": "Final Inspection"
        },
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1.00000,
        "weight": 12.0000000000,
        "volume": 12.0000000000,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12.00000,
        "amount": 12.00000,
        "altAmount": 0,
        "picked": 0.00000,
        "shipped": 1.00000,
        "invoiced": 1.00000,
        "produced": 0,
        "returned": 0,
        "cost": 1.00000,
        "margin": 0.11000,
        "listprice": 20.00000,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": [],
        "toBin": null
      }
    ]
  }
```


### Create

Creates a new rental return.

```
POST /api/v2/rentalreturn
```


The post body should include the required fields of the rental return object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the rental return object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Rental Return transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Rental Return transaction.

A successful call returns the newly created rental return.

### Query

Returns a list of rental return objects.

```
GET /api/v2/rentalreturn
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of rental return objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/rentalreturn?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&fromLocation=warehouse&toLocation=Out%20for%20Rental&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`status`** *(open/closed)*
  Filters results by whether the transaction is open or closed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`fromLocation`** *(string)*
  Filters rental return records according to the name of the originating location.


- **`toLocation`** *(string)*
  Filters rental return records according to the name of the destination location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single rental return object if a valid id is provided.

```
GET /api/v2/rentalreturn/:id
```


Example:


```
GET /api/v2/rentalreturn/123
```


### Update

Updates a specific rental return by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/rentalreturn/:id
```


Example:


```
PUT /api/v2/rentalreturn/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Rental Return transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Rental Return transaction.

This call returns the updated RentalReturn object.

### Delete

Deletes a specific rental return provided by id.

```
DELETE /api/v2/rentalreturn/:id
```


Example:


```
DELETE /api/v2/rentalreturn/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Return

A return transaction is to an RMA what an item receipt is to a PO. It is a record that you actually received the goods from a customer.

### Object

#### Return object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a return, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`currency`** *(reference)*
  Currency for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`shippingMethod`** *(reference)*
  Shipping method for this return.


- **`trackingNumber`** *(string)*
  The carrier's tracking number for this return.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`shipBy`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date by which this order should be shipped.


- **`shippingAmount`** *(decimal)*
  Shipping amount for this transaction.


- **`total`** *(decimal)*
  Transaction total.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of return line items)*
  The lines for this return.  See object structure below.


#### Return line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this return line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on this return transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The sales amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  the number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The percentage discount applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Bin location where returned item will be stored.


- **`lot`** *(reference)*
  Returned item lot.


- **`serials`** *(array of references)*
  Returned item serial number(s).


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "SO-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "salesRep": null,
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "shippingMethod": {
      "id": 12,
      "name": "FedEx"
    },
    "trackingNumber": "FL8ES0FLSK930SFDANV8",
    "linkedTransaction": null,
    "exchangeRate": 1.00000000,
    "customerMessage": null,
    "comment": null,
    "customerNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "shipBy": "",
    "shippingAmount": 0.00000,
    "total": 12,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "altAmount": 0,
        "picked": 0,
        "shipped": 1,
        "invoiced": 1,
        "produced": 0,
        "returned": 0,
        "cost": 1,
        "margin": 1100,
        "listprice": 0,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": null
      }
    ]
  }
```


### Create

Creates a new return.

```
POST /api/v2/return
```


The post body should include the required fields of the return object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the return object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Return transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Return transaction.

A successful call returns the newly created return.

### Query

Returns a list of return objects.

```
GET /api/v2/return
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of return objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/return?start=101&maxresults=100&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


- **`location`** *(string)*
  Filters transactions by location name.


### Read

Returns a single return object if a valid id is provided.

```
GET /api/v2/return/:id
```


Example:


```
GET /api/v2/return/123
```


### Update

Updates a specific return by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/return/:id
```


Example:


```
PUT /api/v2/return/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Return transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Return transaction.

This call returns the updated Return object.

### Delete

Deletes a specific return provided by id.

```
DELETE /api/v2/return/:id
```


Example:


```
DELETE /api/v2/return/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Return To Vendor

A return to vendor, or RTV, is a transaction in which goods are returned due to an erroneous shipment or damage during delivery.

### Object

#### Return To Vendor object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this item receipt has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a item receipt, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`vendor`** *(reference)*
  Vendor from which these items were received.


- **`location`** *(reference)*
  Location where these items were stored.


- **`account`** *(reference)*
  Account to which the transaction amount should be debited.


- **`department`** *(reference)*
  Department for this transaction.


- **`shippingMethod`** *(reference)*
  Shipping method for transaction.


- **`trackingNumber`** *(string)*
  The carrier's tracking number for this RTV.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this RTV.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the vendor.


- **`vendorNotes`** *(string)*
  Field for internal notes about vendor.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`total`** *(decimal)*
  Transaction total


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record


- **`hasSignature`**
  Reserved for future use.


- **`createVendorCredit`** *(boolean)*
  Send a vendor credit to accounting software?


- **`keys`**
  Reserved for future use.


- **`values`**
  Reserved for future use.


- **`lines`** *(array of return to vendor lines)*
  The lines for this RTV.  See object structure below.


#### Return To Vendor line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this RTV item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the RTV transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`vendorPartNumber`** *(string)*
  Self-explanatory.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`customer`** *(reference)*
  The customer this line item is targeted for, if any.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this RTV.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The purchase price for this line item. The amount must equal the quantity multiplied by the unit price.


- **`received`** *(decimal)*
  The quantity of this line item that was received.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`lotExpiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Unused.


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "IR-12345",
    "date": "2019-05-08T09:13:00",
    "vendor": {
      "id": 23,
      "name": "ABC Plastics"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "account": {
      "id": 107,
      "name": "Cash on hand"
    }
    "department": null,
    "shippingMethod": {
      "id": 11,
      "name": "FedEx"
    },
    "trackingNumber": "GVZ382398GF899S2",
    "linkedTransaction": null,
    "comment": null,
    "vendorNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Our-Acct-No",
        "value": "ABC84729",
        "dataType": "String"
      }
    ],
    "total": 12,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "createVendorCredit": false,
    "keys": null,
    "values": null,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "vendorPartNumber": null,
        "class": null,
        "job": null,
        "workcenter": null,
        "customer": null,
        "tax": {
          "taxable": false,
          "taxCode": {
            "id": 3,
            "name": "NON"
          }
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "received": 0,
        "uom": {
          "id": 1,
          "name": "each"
        },
        "bin": null,
        "lot": {
          "id": 17,
          "name": "B24XP9381"
        },
        "lotExpiration": null,
        "serials": [
          {
            "id": 837,
            "name": "48147G489"
          },
          {
            "id": 845,
            "name": "48147G498"
          }
        ]
      }
    ],
  }
```


### Create

Creates a new return to vendor.

```
POST /api/v2/returntovendor
```


The post body should include the required fields of the return to vendor object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the return to vendor object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Vendor, Item) cannot be created in this Create Return To Vendor transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Return To Vendor transaction.

A successful call returns the newly created return to vendor.

### Query

Returns a list of return to vendor objects.

```
GET /api/v2/returntovendor
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of return to vendor objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/returntovendor?start=101&maxresults=100&status=open&location=WHSE10&from=2019-05-01T00:00:00&to=2019-05-31T00:59:59&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`status`** *(open/closed)*
  Filters results by whether the transaction is open or closed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, vendor name, or location name.


- **`archived`** *(string)*
  "yes": return only archived transactions; "no": return only transactions that have not been archived.


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single return to vendor object if a valid id is provided.

```
GET /api/v2/returntovendor/:id
```


Example:


```
GET /api/v2/returntovendor/123
```


### Update

Updates a specific return to vendor by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/returntovendor/:id
```


Example:


```
PUT /api/v2/returntovendor/123
```


Note that new referenced records (Vendor, Item) cannot be created in this Create Return To Vendor transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Return To Vendor transaction.

This call returns the updated ReturnToVendor object.

### Delete

Deletes a specific return to vendor provided by id.

```
DELETE /api/v2/returntovendor/:id
```


Example:


```
DELETE /api/v2/returntovendor/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Rma

An RMA (Return Merchandise Authorization) is a form issued to a customer that permits the return of one or more items.

### Object

#### RMA object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of an RMA, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`expiration`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date this RMA expires.


- **`shippingMethod`** *(reference)*
  Shipping method for this RMA.


- **`trackingNumber`** *(string)*
  The carrier's tracking number for this RMA.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`total`** *(decimal)*
  Transaction total.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of RMA line items)*
  The lines for this RMA.  See object structure below.


#### RMA line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this RMA line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on this RMA transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this line.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The sales amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  the number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line item.


- **`margin`** *(decimal)*
  The margin for this line item.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The discount percentage applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line item.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "SO-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "salesRep": null,
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "expiration": "2019-06-08T09:13:00",
    "shippingMethod": {
      "id": 12,
      "name": "FedEx"
    },
    "trackingNumber": "FL8ES0FLSK930SFDANV8",
    "customerMessage": null,
    "comment": null,
    "customerNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "total": 12,
    "closed": true,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "altAmount": 0,
        "picked": 0,
        "shipped": 1,
        "invoiced": 1,
        "produced": 0,
        "returned": 0,
        "cost": 1,
        "margin": 1100,
        "listprice": 0,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": null
      }
    ]
  }
```


### Create

Creates a new rma.

```
POST /api/v2/rma
```


The post body should include the required fields of the rma object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the rma object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create RMA transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the RMA transaction.

A successful call returns the newly created rma.

### Query

Returns a list of rma objects.

```
GET /api/v2/rma
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of rma objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/rma?start=101&maxresults=100&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


status
string: open/closed

Filters results by whether the transaction is open or closed.

- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single rma object if a valid id is provided.

```
GET /api/v2/rma/:id
```


Example:


```
GET /api/v2/rma/123
```


### Update

Updates a specific rma by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/rma/:id
```


Example:


```
PUT /api/v2/rma/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create RMA transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the RMA transaction.

This call returns the updated RMA object.

### Delete

Deletes a specific rma provided by id.

```
DELETE /api/v2/rma/:id
```


Example:


```
DELETE /api/v2/rma/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Sales Order

A sales order is an order from a customer to buy products or services at a specified price. Sales orders are non-posting transactions, meaning that they do not impact your financials until they are converted into shipments and/or invoices.

### Object

#### Sales Order object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a sales order, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`createCustomerIfNotFound`** *(boolean)*
  If true, and the customer is not found, this option will create a new customer record. Only valid on POST.


- **`location`** *(reference)*
  Location for this transaction.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`terms`** *(reference)*
  Payment terms.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction is assigned.


- **`orderStage`** *(reference)*
  The order stage of this transaction.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`currency`** *(reference)*
  Currency used for transaction, if multicurrency is enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this sales order. Must be an estimate transaction.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`statusMessage`** *(string)*
  Status message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`customerPO`** *(string)*
  Customer purchase order field.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subtotal`** *(decimal)*
  Subtotal for transaction.


- **`discountPercent`** *(decimal)*
  Discount percentage field.


- **`discountAmount`** *(decimal)*
  Deposit amount field.


- **`taxPercent`** *(decimal)*
  Tax percentage field.


- **`taxAmount`** *(decimal)*
  Tax amount field.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`total`** *(decimal)*
  Transaction total.


- **`discountTaxable`** *(boolean)*
  True if discount is taxable, false if not.


- **`shippingTaxable`** *(boolean)*
  True if shipping is taxable, false if not.


- **`dropship`** *(boolean)*
  True if order is to be drop shipped, false if not.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`statusLink`** *(string)*
  Link to OrderFacts page for this transaction, if enabled.


- **`lines`** *(array of sales line items)*
  The lines for the sales order.  See object structure below.


#### Sales Order line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this sales line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the sales order transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this sales order. Must be an estimate transaction.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  The number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The discount percentage applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "SO-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "terms": {
      "id": 11,
      "name": "NET 30"
    },
    "salesRep": null,
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "priority": null,
    "assignedToUser": null,
    "orderStage": null,
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "serial": null,
    "linkedTransaction": null,
    "exchangeRate": 1,
    "customerMessage": null,
    "statusMessage": null,
    "comment": null,
    "customerNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "customerPO": null,
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "discountPercent": 0,
    "discountAmount": 0,
    "taxPercent": 8.25,
    "taxAmount": 0,
    "shippingAmount": 0,
    "total": 12,
    "discountTaxable": true,
    "shippingTaxable": true,
    "dropShip": false,
    "closed": true,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "statusLink": "",
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "altAmount": 0,
        "picked": 0,
        "shipped": 1,
        "invoiced": 1,
        "produced": 0,
        "returned": 0,
        "cost": 1,
        "margin": 1100,
        "listprice": 0,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": null
      }
    ]
  }
```


### Create

Creates a new sales order.

```
POST /api/v2/salesorder
```


The post body should include the required fields of the sales order object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the sales order object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Sales Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Sales Order transaction.

A successful call returns the newly created sales order.

### Query

Returns a list of sales order objects.

```
GET /api/v2/salesorder
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of sales order objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/salesorder?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&channel=catalog&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


status
string: open/closed

Filters results by whether the transaction is open or closed.

summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, customerPO, or customer name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`channel`** *(string)*
  Filters transactions according to the name of the channel.


- **`orderStage`** *(string)*
  Filters transactions according to the name of the order stage.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single sales order object if a valid id is provided.

```
GET /api/v2/salesorder/:id
```


Example:


```
GET /api/v2/salesorder/123
```


### Update

Updates a specific sales order by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/salesorder/:id
```


Example:


```
PUT /api/v2/salesorder/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Sales Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Sales Order transaction.

This call returns the updated SalesOrder object.

### Delete

Deletes a specific sales order provided by id.

```
DELETE /api/v2/salesorder/:id
```


Example:


```
DELETE /api/v2/salesorder/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Sales Receipt

A sales receipt is a record of a completed sales transaction.

### Object

#### Sales Receipt object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a sales receipt, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`createCustomerIfNotFound`** *(boolean)*
  If true, and the customer is not found, this option will create a new customer record. Only valid on POST.


- **`location`** *(reference)*
  Location for this transaction.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`paymentMethod`** *(reference)*
  Payment method for this transaction.


- **`depositAccount`** *(reference)*
  Account to which funds were deposited for this transaction.


- **`salesRep`** *(reference)*
  Sales representative for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction is assigned.


- **`orderStage`** *(reference)*
  The order stage of this transaction.


- **`taxCode`** *(reference)*
  Tax code for transaction.


- **`currency`** *(reference)*
  Currency used for transaction, if multicurrency is enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this sales receipt. Must be an estimate transaction.


- **`exchangeRate`** *(decimal)*
  The exchange rate used for this transaction, if multicurrency is enabled.


- **`customerMessage`** *(string)*
  Customer message field.


- **`statusMessage`** *(string)*
  Status message field.


- **`comment`** *(string)*
  This comment is not visible to the customer on SOS-generated PDFs and emails, but the comment does appear on customer statements generated in QuickBooks.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`customerPO`** *(string)*
  Customer purchase order field.


- **`depositPercent`** *(decimal)*
  Deposit percentage field.


- **`depositAmount`** *(decimal)*
  Deposit amount field.


- **`subtotal`** *(decimal)*
  Subtotal for transaction.


- **`discountPercent`** *(decimal)*
  Discount percentage field.


- **`discountAmount`** *(decimal)*
  Discount amount field.


- **`taxPercent`** *(decimal)*
  Tax percentage field.


- **`taxAmount`** *(decimal)*
  Tax amount field.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`total`** *(decimal)*
  Transaction total.


- **`discountTaxable`** *(boolean)*
  True if discount is taxable, false if not.


- **`shippingTaxable`** *(boolean)*
  True if shipping is taxable, false if not.


- **`dropship`** *(boolean)*
  True if order is to be drop shipped, false if not.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`statusLink`** *(string)*
  Link to OrderFacts page for this transaction, if enabled.


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this sales receipt, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this sales receipt, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`lines`** *(array of sales line items)*
  The lines for the sales receipt.  See object structure below.


#### Sales Receipt line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this sales line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on the sales receipt transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  The tax information for this line, if enabled.


- **`linkedTransaction`** *(linked transaction type)*
  The transaction linked to this sales receipt. Must be an estimate transaction.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  The sales amount for this line item. The amount must equal the quantity multiplied by the unit price.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  The number of items picked on this line.


- **`shipped`** *(decimal)*
  The number of items shipped on this line.


- **`invoiced`** *(decimal)*
  the number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  The cost for this line.


- **`margin`** *(decimal)*
  The margin for this line.


- **`listPrice`** *(decimal)*
  The list price for this item.


- **`percentDiscount`** *(decimal)*
  The percentage discount applied to this line.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line item.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "SO-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "paymentMethod": null,
    "depositAccount": {
      "id": 33,
      "name": "Undeposited Funds"
    }
    "salesRep": null,
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "priority": null,
    "assignedToUser": null,
    "orderStage": null,
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    },
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "linkedTransaction": null,
    "exchangeRate": 1,
    "customerMessage": null,
    "statusMessage": null,
    "comment": null,
    "customerNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "customerPO": null,
    "depositPercent": 0,
    "depositAmount": 0,
    "subTotal": 12,
    "discountPercent": 0,
    "discountAmount": 0,
    "taxPercent": 8.25,
    "taxAmount": 0,
    "shippingAmount": 0,
    "total": 12,
    "discountTaxable": true,
    "shippingTaxable": true,
    "dropShip": false,
    "closed": true,
    "archived": false,
    "summaryOnly": false,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "hasSignature": false,
    "statusLink": "",
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": {
          "taxable": false,
          "taxCode": null
        },
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 12,
        "amount": 12,
        "altAmount": 0,
        "picked": 0,
        "shipped": 1,
        "invoiced": 1,
        "produced": 0,
        "returned": 0,
        "cost": 1,
        "margin": 1100,
        "listprice": 0,
        "percentdiscount": 0,
        "duedate": "2019-05-08T00:00:00",
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": null
      }
    ]
  }
```


### Create

Creates a new sales receipt.

```
POST /api/v2/salesreceipt
```


The post body should include the required fields of the sales receipt object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the sales receipt object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Sales Receipt transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Sales Receipt transaction.

A successful call returns the newly created sales receipt.

### Query

Returns a list of sales receipt objects.

```
GET /api/v2/salesreceipt
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of sales receipt objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/salesreceipt?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&channel=catalog&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


status
string: open/closed

Filters results by whether the transaction is open or closed.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, customerPO, or customer name.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`channel`** *(string)*
  Filters transactions according to the name of the channel.


- **`orderStage`** *(string)*
  Filters transactions according to the name of the order stage.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single sales receipt object if a valid id is provided.

```
GET /api/v2/salesreceipt/:id
```


Example:


```
GET /api/v2/salesreceipt/123
```


### Update

Updates a specific sales receipt by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/salesreceipt/:id
```


Example:


```
PUT /api/v2/salesreceipt/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Sales Receipt transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Sales Receipt transaction.

This call returns the updated SalesReceipt object.

### Delete

Deletes a specific sales receipt provided by id.

```
DELETE /api/v2/salesreceipt/:id
```


Example:


```
DELETE /api/v2/salesreceipt/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Serial Number

Serialized inventory allows you to track individual units of an item, rather than quantities only. A serial number is assigned to each unit, and the number stays with the unit as it goes through the system.

### Object

#### Serial object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The serial identification number.


- **`item`** *(reference)*
  The item associated with this serial number.


- **`location`** *(reference)*
  The location for this serial number.


- **`customer`** *(reference)*
  The customer associated with this serial number.


- **`warranty`** *(warranty information)*
  Self-explanatory.


- **`description`** *(string)*
  Default description for this serial number.


- **`status`** *(string)*
  The status of this serial number: "In Stock", "Used", "Shipped", or "Adjusted Out".


- **`cost`** *(decimal)*
  Cost of this serialized item.


- **`net`** *(decimal)*
  Net cost of this serialized item.


- **`hasImage`** *(boolean)*
  True if a product image is available for this serialized item. False, if not.


- **`imageAsBase64String`** *(string)*
  Binary image of this item, encoded as a Base64 string.


- **`imageChanged`** *(boolean)*
  True if a new item image is being sent with this create or update transaction. False, if not.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


**Example JSON**

```json
{ 
  "id":123,
  "syncToken":0,
  "starred":0,
  "number":"988CP2382019",
  "item": { 
    "id": 64,
    "name": 'Widget, 1/4"'
  },
  "location": { 
    "id": 49,
    "name": 'Warehouse 17'
  },
  "customer": { 
    "id": 387,
    "name": 'ABC Plastics'
  },
  "warranty": {
    "start": ""2019-05-08T09:13:00"",
    "end": ""2020-05-08T09:13:00"",
    "warranty": {
      "id": 1,
      "name": "1 Year Limited"
    }
  },
  "description":"",
  "status": "Used",
  "cost": 50.0,
  "net": -50.0,
  "hasImage": false,
  "summaryOnly": false,
  "imageAsBase64String": null,
  "imageChanged": false,
  "customFields":[ 
    { 
      "id":5,
      "name":"Checkbox",
      "value":"false",
      "dataType":"Boolean"
    }
  ],
}
```


### Create

Creates a new serial.

```
POST /api/v2/serial
```


The post body should include the required fields of the serial object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the serial object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer) cannot be created in this Create Serial transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Serial transaction.

A successful call returns the newly created serial.

### Query

Returns a list of serial objects.

```
GET /api/v2/serial
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of serial objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/serial?start=101&maxresults=100&location=Warehouse%201&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, description, or item name.


- **`location`** *(string)*
  The name of a location to filter the items.


- **`itemId`** *(number)*
  The id of the item to filter the items.


status
string: instock, used, shipped, adjustedout

Filters results by the status of the serial item.

- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single serial object if a valid id is provided.

```
GET /api/v2/serial/:id
```


Example:


```
GET /api/v2/serial/123
```


### Update

Updates a specific serial by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/serial/:id
```


Example:


```
PUT /api/v2/serial/123
```


Note that new referenced records (Customer) cannot be created in this Create Serial transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Serial transaction.

This call returns the updated Serial object.

### Delete

Deletes a specific serial provided by id.

```
DELETE /api/v2/serial/:id
```


Example:


```
DELETE /api/v2/serial/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Shipment

In SOS Inventory, a shipment moves inventory from your company to the customer. The process does not necessarily mean that you actually shipped it. If, for example, a customer picks up the items from your location, a shipment transaction is still needed to indicate the items were removed from inventory.

### Object

#### Shipment object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a shipment, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`billing`** *(transaction address)*
  Billing address.


- **`shipping`** *(transaction address)*
  Shipping address.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction is assigned.


- **`shippingMethod`** *(reference)*
  Shipping method used for this transaction.


- **`orderStage`**
  Unused.


- **`taxCode`**
  Unused.


- **`linkedTransaction`**
  Unused.


- **`customerMessage`** *(string)*
  Customer message field.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`customerPO`** *(string)*
  Customer purchase order field.


- **`shipBy`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Date by which this order should be shipped.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`total`**
  Unused.


- **`forceToShipStation`** *(boolean)*
  A true response sends the transaction to ShipStation (shipping software) the next time it retrieves data from SOS, even if ShipStation does not request it.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`trackingLink`** *(string)*
  Link to a shipment tracking page for this transaction, if available.


- **`createBillForShippingAmount`** *(boolean)*
  A true response generates a bill to the customer for the shipping amount. Valid only on create and update.


- **`lines`** *(array of shipment line items)*
  The lines for this shipment.  See object structure below.


#### Shipment line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this shipment line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on this shipment transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`**
  Unused.


- **`linkedTransaction`**
  Unused.

The transaction linked to this line.

- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`**
  Unused.


- **`amount`**
  Unused.


- **`altAmount`**
  Unused.


- **`picked`**
  Unused.


- **`shipped`**
  Unused.


- **`invoiced`** *(decimal)*
  The number of items invoiced on this line.


- **`produced`**
  Unused.


- **`returned`**
  Unused.


- **`cost`**
  Unused.


- **`margin`**
  Unused.


- **`listPrice`**
  Unused.


- **`percentDiscount`**
  Unused.


- **`dueDate`**
  Unused.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Bin where this item is located.


- **`lot`** *(reference)*
  Lot to which this item belongs.


- **`serials`** *(array of references)*
  Serial number references for this line item.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "SO-12345",
    "date": "2019-05-08T09:13:00",
    "customer": {
      "id": 23,
      "name": "Test Customer"
    },
    "location": {
      "id": 1,
      "name": "Warehouse"
    },
    "billing": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "shipping": {
      "company": "Test Company",
      "contact": null,
      "phone": "+18175551212",
      "email": "email@example.com",
      "addressName": "",
      "addressType": "",
      "address": {
        "line1": "123 Main",
        "line2": null,
        "line3": null,
        "line4": null,
        "line5": null,
        "city": "Syracuse",
        "stateProvince": "NY",
        "postalCode": "13202",
        "country": "US"
      }
    },
    "channel": {
      "id": 3,
      "name": "Catalog"
    },
    "department": null,
    "priority": null,
    "assignedToUser": null,
    "shippingMethod": { 
      "id": 2,
      "name": "UPS"
    },
    "orderStage": null,
    "taxCode": null,
    "linkedTransaction": null,
    "customerMessage": null,
    "comment": null,
    "customerNotes": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "customerPO": null,
    "shipBy": "",
    "shippingAmount": 0,
    "total": 0,
    "forceToShipStation": false,
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "trackingLink": "",
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "tax": null,
        "linkedTransaction": null,
        "description": null,
        "quantity": 1,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "unitprice": 0,
        "amount": 0,
        "altAmount": 0,
        "picked": 0,
        "shipped": 0,
        "invoiced": 1,
        "produced": 0,
        "returned": 0,
        "cost": null,
        "margin": null,
        "listprice": 0,
        "percentdiscount": 0,
        "duedate": null,
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "bin": null,
        "lot": null,
        "serials": null
      }
    ]
  }
```


### Create

Creates a new shipment.

```
POST /api/v2/shipment
```


The post body should include the required fields of the shipment object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the shipment object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Shipment transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Shipment transaction.

A successful call returns the newly created shipment.

### Query

Returns a list of shipment objects.

```
GET /api/v2/shipment
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of shipment objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/shipment?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&location=warehouse&customerId=237&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the shipment will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, comment, customerPO, trackingNumber, customer name or location name.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`location`** *(string)*
  Filters transactions according to the name of the location.


- **`customerId`** *(number)*
  Filters transactions according to the customer id of the customer.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single shipment object if a valid id is provided.

```
GET /api/v2/shipment/:id
```


Example:


```
GET /api/v2/shipment/123
```


### Update

Updates a specific shipment by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/shipment/:id
```


Example:


```
PUT /api/v2/shipment/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Shipment transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Shipment transaction.

This call returns the updated Shipment object.

### Delete

Deletes a specific shipment provided by id.

```
DELETE /api/v2/shipment/:id
```


Example:


```
DELETE /api/v2/shipment/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Transfer

Transfer transactions record the movement of inventory from one location to another.

### Object

#### Transfer object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of a shipment, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`fromLocation`** *(reference)*
  Location from which inventory is being transferred.


- **`toLocation`** *(reference)*
  Location to which inventory is being transferred.


- **`department`** *(reference)*
  Department for this transaction.


- **`shippingMethod`** *(reference)*
  Shipping method for this transaction.


- **`trackingNumber`** *(string)*
  Carrier's tracking number.


- **`shippingAmount`** *(decimal)*
  Shipping amount field.


- **`createBillForShippingAmount`** *(boolean)*
  If true, the system will create a bill from the vendor associated with the shipping method. Valid only on create and update.


- **`comment`** *(string)*
  Transaction comment.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`archived`** *(boolean)*
  Is the transaction archived?


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of line items)*
  The lines for this transfer.  See object structure below.


#### Transfer line item object
- **`id`** *(integer)*
  Unique identifier for this record. ID field is ignored on create requests.

The unique identifier for this transfer item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line on this transaction.


- **`item`** *(reference)*
  The item this line represents.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`lot`** *(reference)*
  Lot to which this item belongs.


- **`fromBin`** *(reference)*
  Bin from which inventory is being transferred.


- **`toBin`** *(reference)*
  Bin to which inventory is being transferred.


- **`description`** *(string)*
  The item description.


- **`quantity`** *(decimal)*
  The quantity of this line item.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`serials`** *(array of references)*
  Serial number references for this line item.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "number": "TR-12345",
    "date": "2019-05-08T09:13:00",
    "total": 0.0,
    "fromLocation": {
      "id": 1,
      "name": "Warehouse"
    },
    "toLocation": {
      "id": 3,
      "name": "Outdoor Storage"
    },
    "department": null,
    "shippingMethod": {
      "id": 7,
      "name": "UPS Ground"
    },
    "trackingNumber": "F84FSOI2O3FJV90012S",
    "shippingAmount": 0,
    "createBillForShippingAmount": true,
    "comment": null,
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "archived": false,
    "summaryOnly": false,
    "hasSignature": false,
    "lines": [
      {
        "id": 123345,
        "lineNumber": 1,
        "item": {
          "id": 851,
          "name": "Widget"
        },
        "class": null,
        "job": null,
        "workcenter": null,
        "weight": 12,
        "volume": 12,
        "weightunit": "lb",
        "volumeunit": "cbm",
        "lot": null,
        "fromBin": {
          "id": 2,
          "name": "C18"
        },
        "toBin": {
          "id": 41,
          "name": "J30"
        },
        "description": null,
        "quantity": 1,
        "uom": {
          "id": 2,
          "name": "doz"
        },
        "serials": null
      }
    ]
  }
```


### Create

Creates a new transfer.

```
POST /api/v2/transfer
```


The post body should include the required fields of the transfer object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the transfer object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Item) cannot be created in this Create Transfer transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Transfer transaction.

A successful call returns the newly created transfer.

### Query

Returns a list of transfer objects.

```
GET /api/v2/transfer
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of transfer objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

GET GET /api/v2/transfer?start=101&maxresults=100&status=open&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&fromLocation=warehouse&toLocation=Out%20for%20Rental&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the shipment will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, id, comment, from location name, or to location name.


- **`archived`** *(string)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`fromLocation`** *(string)*
  Filters transfer records according to the name of the originating location.


- **`toLocation`** *(string)*
  Filters transfer records according to the name of the destination location.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single transfer object if a valid id is provided.

```
GET /api/v2/transfer/:id
```


Example:


```
GET /api/v2/transfer/123
```


### Update

Updates a specific transfer by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/transfer/:id
```


Example:


```
PUT /api/v2/transfer/123
```


Note that new referenced records (Item) cannot be created in this Create Transfer transaction. New referenced records must be first created through their own API endpoint, then referenced here by ID when creating the Transfer transaction.

This call returns the updated Transfer object.

### Delete

Deletes a specific transfer provided by id.

```
DELETE /api/v2/transfer/:id
```


Example:


```
DELETE /api/v2/transfer/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Vendor

### Object

#### Vendor object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided when creating a customer.


- **`starred`** *(integer)*
  Indicates if this vendor has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be 1 color of star or 3 colors of star. See  company setting in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`name`** *(string)*
  The name by which you look up this vendor.


- **`email`** *(string)*
  Vendor email address.


- **`website`** *(string)*
  Include the entire address, like "http://www.acompany.com".


- **`phone`** *(string)*
  Self-explanatory. No format is enforced.


- **`mobile`** *(string)*
  Self-explanatory. No format is enforced.


- **`altPhone`** *(string)*
  Self-explanatory. No format is enforced.


- **`fax`** *(string)*
  Self-explanatory. No format is enforced.


- **`companyName`** *(string)*
  Self-explanatory.


- **`contact`** *(contact)*
  The person to contact regarding this vendor.


- **`address`** *(company address)*
  The vendor's billing address.


- **`terms`** *(reference)*
  Payment terms.


- **`accountNumber`** *(string)*
  Self-explanatory.


- **`currency`** *(reference)*
  Currency used for vendor, if multicurrency is enabled.


- **`taxCode`** *(reference)*
  Tax type for this vendor.


- **`showOnForms`** *(boolean)*
  True if vendor appears in dropdown lists on purchasing forms. False, if not.


- **`notes`** *(string)*
  The company’s internal notes about this vendor. These notes are not visible to the vendor.”


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  Indicates if the summary parameter was set when retrieving back this record


- **`lastSync`** *(date)*
  The last successful sync time (GMT) for this vendor, if syncronizing with Quickbooks.

New October 2nd

The last successful sync time (GMT) for this vendor, if syncronizing with Quickbooks.

- **`syncMessage`** *(string)*
  The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

New October 2nd

The sync error message if the last sync attempt failed with Quickbooks. This will be empty if synchronization is successful.

- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`altAddresses`** *(array of vendor addresses)*
  See the address field for address format.


**Example JSON**

```json
{
    "id": 123,
    "starred": 0,
    "syncToken": 0,
    "name": "ABC Plastics",
    "email": "mike@abcplastics.com",
    "website": "https://abc.com",
    "phone": "817-555-1212",
    "mobile": "817-555-2121",
    "altPhone": null,
    "fax": null,
    "companyName": "Good Supplier, Inc.",
    "contact" {
      "title": "Ms",
      "firstName": "Diane",
      "lastName": "Allen",
      "suffix": null
    },
    "address": {
      "line1": "123 Main St",
      "line2": null,
      "line3": null,
      "line4": null,
      "line5": null,
      "city": "Syracuse",
      "stateProvince": "NY",
      "postalCode": "13202",
      "country": "US"
    },
    "terms": {
      "id": 11,
      "name": "NET 30"
    },
    "accountNumber": "87-3049"
    "currency": {
      "id": 42,
      "name": "USD"
    },
    "taxCode": {
      "id": 5,
      "name": "Sales Tax"
    }
    "showOnForms": true,    
    "notes": null,
    "archived": false,
    "summaryOnly": false,
    "lastSync": "2019-10-22T00:00:00",
    "syncMessage": "",
    "customFields": [
      {
        "id": 5,
        "name": "Checkbox",
        "value": "false",
        "dataType": "Boolean"
      },
      {
        "id": 13,
        "name": "Cust-Acct-No",
        "value": null,
        "dataType": "Number"
      }
    ],
    "altAddresses": [],
  }
```


### Create

Creates a new vendor.

```
POST /api/v2/vendor
```


The post body should include the required fields of the vendor object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the vendor object or for the line items, as these ids will be assigned by the system.

A successful call returns the newly created vendor.

### Query

Returns a list of vendor objects.

```
GET /api/v2/vendor
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of vendor objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/vendor?start=101&maxresults=100&summary=yes&archived=no&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is included on the the query, summary records will be returned that do not populate every field.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: name or notes.


- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single vendor object if a valid id is provided.

```
GET /api/v2/vendor/:id
```


Example:


```
GET /api/v2/vendor/123
```


### Update

Updates a specific vendor by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/vendor/:id
```


Example:


```
PUT /api/v2/vendor/123
```


This call returns the updated Vendor object.

### Delete

Deletes a specific vendor provided by id.

```
DELETE /api/v2/vendor/:id
```


Example:


```
DELETE /api/v2/vendor/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## Work Order

A work order is a directive to produce a specified number of items. SOS Inventory allows you to provide detailed instructions on the work order about how to make each item. Work orders are non-posting transactions. They do not affect your inventory until the manufacturing is recorded using a build or process transaction.

### Object

#### Work Order object

**Attributes**


- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.


- **`starred`** *(integer)*
  Indicates if this transaction has been starred. A value of 0 = no star; 1 or 1-3 = starred. Star colors  depend on application configuration. This could be one color of star or three colors of stars. See Company Settings in the user guide for more details.


- **`syncToken`** *(integer)*
  Indicates the current version of this record. If you receive an error when updating a record, it is because your syncToken is for an older version of the record than that which is currently in the database. Please GET the latest version prior to updating.


- **`number`** *(string)*
  The order number for this record.  If you wish to use the automatic numbering capability  on creation of an order, pass the string “auto”.


- **`date`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Transaction date.


- **`customer`** *(reference)*
  Customer for this transaction.


- **`location`** *(reference)*
  Location for this transaction.


- **`channel`** *(reference)*
  Channel (e.g., Catalog, Retail Store) for this transaction.


- **`department`** *(reference)*
  Department for this transaction.


- **`priority`** *(reference)*
  The degree of importance or urgency assigned to this transaction.


- **`assignedToUser`** *(reference)*
  User to whom this transaction is assigned.


- **`linkedTransaction`** *(linked transaction type)*
  The order linked to this transaction.


- **`comment`** *(string)*
  The company’s internal comment about this transaction. This comment is not visible to the customer.


- **`customerNotes`** *(string)*
  Field for internal notes about customer.


- **`customFields`** *(array of custom fields)*
  The list of custom fields for this object type.


- **`total`** *(number)*
  Total inputs on this work order.


- **`closed`** *(boolean)*
  True if transaction is closed, false if not.


- **`archived`** *(boolean)*
  True if item is archived, false if not.


- **`summaryOnly`** *(boolean)*
  True if the summary parameter was set when this record was retrieved. False if not.


- **`hasSignature`**
  Reserved for future use.


- **`lines`** *(array of work order lines)*
  The lines for this work order. See object structure below.


#### Work Order line item object
- **`id`** *(integer)*
  Unique identifier for this record. Must not be provided on create transactions.

The unique identifier for this line item. ID field is ignored on create requests.

- **`lineNumber`** *(integer)*
  The line number for this line.


- **`item`** *(reference)*
  The line item to be made.


- **`class`** *(reference)*
  The class for this line.


- **`job`** *(reference)*
  The job for this line, if enabled.


- **`workcenter`** *(reference)*
  The related work center for the job.


- **`tax`** *(tax information object)*
  Unused.


- **`description`** *(string)*
  The instructions for this line.


- **`quantity`** *(decimal)*
  The quantity for this line item.


- **`weight`** *(decimal)*
  The weight of this line.


- **`volume`** *(decimal)*
  The volume of this line.


- **`weightunit`** *(string)*
  The unit for the item's weight value.


- **`volumeunit`** *(string)*
  The unit for the item's volume value.


- **`unitPrice`** *(decimal)*
  The unit price for this item.  Must be above the item’s minimum price, if set.


- **`amount`** *(decimal)*
  Unused.


- **`altAmount`**
  Unused.


- **`picked`** *(decimal)*
  Unused.


- **`shipped`** *(decimal)*
  Unused.


- **`invoiced`** *(decimal)*
  Unused.


- **`produced`**
  The number of items produced.


- **`returned`**
  Unused.


- **`cost`** *(decimal)*
  Unused.


- **`margin`** *(decimal)*
  Unused.


- **`listPrice`** *(decimal)*
  Unused.


- **`percentDiscount`** *(decimal)*
  Unused.


- **`dueDate`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  The due date for this line.


- **`uom`** *(reference)*
  The unit of measure for this line.


- **`bin`** *(reference)*
  Unused.


- **`lot`** *(reference)*
  Unused.


- **`serials`** *(array of references)*
  Unused.


**Example JSON**

```json
{ 
  "id":123,
  "starred":0,
  "syncToken":0,
  "number":"WO1115",
  "date":"2019-09-30T18:59:00",
  "customer":{ 
    "id":244,
    "name":"Joe Smith"
  },
  "location":{ 
    "id":1,
    "name":"Texas"
  },
  "channel":null,
  "department":null,
  "priority":null,
  "assignedToUser":null,
  "linkedTransaction":null,
  "comment":"Sales Order #SO-11135",
  "customerNotes":"Notes",
  "customFields":[ 
    { 
      "id":31,
      "name":"Build/Field",
      "value":null,
      "dataType":"text"
    }
  ],
  "total":0.0,
  "closed":false,
  "archived":false,
  "summaryOnly":false,
  "hasSignature":false,
  "lines":[ 
    { 
      "id":290,
      "lineNumber":1,
      "item":{ 
        "id":1636,
        "name":"Widget"
      },
      "class":null,
      "job":null,
      "workcenter":null,
      "tax":null,
      "description":null,
      "quantity":1.00000,
      "weight":0.0000000000,
      "volume":0.0000000000,
      "weightunit":"lb",
      "volumeunit":"cbm",
      "unitprice":0.0,
      "amount":0.0,
      "altAmount":0.0,
      "picked":0.0,
      "shipped":0.0,
      "invoiced":0.0,
      "produced":0.00000,
      "returned":0.0,
      "cost":null,
      "margin":null,
      "listprice":null,
      "percentdiscount":null,
      "duedate":"2019-09-26T00:00:00",
      "uom":null,
      "bin":null,
      "lot":null,
      "serials":null
    }
  ]
}
```


### Create

Creates a new work order.

```
POST /api/v2/workorder
```


The post body should include the required fields of the work order object as well as any optional fields for which you wish to supply data. Be sure not to include the id field for the work order object or for the line items, as these ids will be assigned by the system.

Note that new referenced records (Customer, Item) cannot be created in this Create Work Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Work Order transaction.

A successful call returns the newly created work order.

### Query

Returns a list of work order objects.

```
GET /api/v2/workorder
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of work order objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/workorder?start=101&maxresults=100&from=2019-09-01T00:00:00&to=2019-09-10T00:00:00&createdsince=2019-09-10T00:00:00&updatedsince=2019-09-10T23:59:59
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


summary

If this parameter is present (the value doesn't matter, and doesn't need to be specified), only the summary attributes of the estimate will be returned.

- **`query`** *(string)*
  This parameter will filter the results by matches of the string on the following fields: number, customer name, or comments.


status
string: closed/open

Filters results by whether the transaction is open or closed.

- **`archived`** *(string: yes/no)*
  A "yes" returns archived records only; a "no" returns only those that have not been archived.


- **`from/to`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Returns records based on the beginning and ending transaction dates specified. Both parameters are optional. Using only one parameter allows filtering in one direction. Example: from=2019-09-01T00:00:00&to=2019-09-10T00:00:00


- **`createdsince/updatedsince`** *(string formatted as YYYY-MM-DDTHH:MM:SS)*
  Filters transactions created or updated since a specified date/time.


### Read

Returns a single work order object if a valid id is provided.

```
GET /api/v2/workorder/:id
```


Example:


```
GET /api/v2/workorder/123
```


### Update

Updates a specific work order by setting the values of the parameters passed. Use a query or read request to retrieve the object with all its attributes, and update those you want to change. Leave any unchanged attributes in the object; otherwise their values will be cleared. (You do not need to include read-only fields.)

```
PUT /api/v2/workorder/:id
```


Example:


```
PUT /api/v2/workorder/123
```


Note that new referenced records (Customer, Item) cannot be created in this Create Work Order transaction. New referenced records must be first created through their respective API endpoints, then referenced here by ID when creating the Work Order transaction.

This call returns the updated WorkOrder object.

### Delete

Deletes a specific work order provided by id.

```
DELETE /api/v2/workorder/:id
```


Example:


```
DELETE /api/v2/workorder/123
```


Returns a status object indicating either the delete was successful ("status": "ok") or the call failed (error message).


---

## References

Quicklinks:
AccountBinsChannelClassCustom fieldDepartmentLocationOrder stagePayment methodPrice tierPrioritySales repShip methodTax codeTermsUnit of measureUserWarrantyWork centerWorker

References and supporting data

Many SOS transactions refer to related records. For example, an item receipt transaction refers to the vendor from whom goods were received. This type of relationship is expressed by using a reference object in the transaction record. (If you are familiar with database concepts, this is much like a foreign key in a table schema. In fact, it is often the case that that is how related records are implemented in SOS Inventory.)

A standard reference object is simply an id and a name. For example, if you retrieved an item receipt record, the record would have a vendor property that looked something like this:

"vendor": { "id": 12, "name": "Vendor ABC" }

When you create or update a transaction, you will often need to refer to a related record. For example, when creating an item receipt transaction, you must supply a reference to a vendor. You can do this in one of two ways:

1. Supply the related record id. Continuing our example, if you were to create a new item receipt related to Vendor ABC, you could specify the vendor property on the new item receipt record like this:

"vendor": {"id": 12 }

or

"vendor": { "id": 12, "name": "Vendor ABC" }

(The name property is optional when referencing by id.)

If a record with the given id does not exist, the transaction add or update will fail.

2. Supply an exact match name. Using this method would look like this:

"vendor": { "name": "Vendor ABC" }
(When using the name lookup method, you must not supply the id property.)

When using a name reference, there must exist exactly one related record in the database with an exact, case-insensitive match to the name supplied. In the example above, the reference would match "Vendor ABC" or "VENDOR Abc". However, if there is more than one match (such as if both "Vendor ABC" and "VENDOR Abc" existed in the vendor table), the transaction add or update would fail.

How do you know the ids or names of related records? Generally speaking, you retrieve a list of those records, which gives you both the id and the name of each related record. For example, you could retrieve vendor records and extract their ids and names.

The documentation that follows lists each of the available configuration endpoints, along with the structure of the returned data from these endpoints. You may query for results in the same manner you query for transactions or retrieve individual records if needed. All the endpoints follow this pattern:

Retrieve all records
```
GET /api/v2/:endpoint
```


Retrieve a single record by id
```
GET /api/v2/:endpoint/:id
```

Example:

```
GET /api/v2/location
```


or

```
GET /api/v2/location/1
```

**Result structure**

count

The number of results returned in this query.

totalCount

The total number of records that match the filters of this query.

data

An array of objects.

status

The status of the query. Will be “ok” if successful, otherwise this matches with the message field to indicate why the call failed.

message

A descriptive message indicating why the query was unsuccessful.

**Arguments**


Query parameters can be used as follows. All parameters are optional.

```
GET /api/v2/:endpoint?start=101&maxresults=100
```

- **`start`** *(number)*
  A cursor used in pagination. This is the row number of the full set of results. The API limits results to a max of 200 results per call. If you want to retrieve the next set of results you can use this parameter to retrive the next set of results. For example if you are retrieving 200 results at a time, you can set start=201 to retrieve the next page of results.


- **`maxresults`** *(number)*
  The maximum number of results you want to return. The default is 200, the maximum value allowed.


**Example JSON**

```json
{
  "count": 61,
  "totalCount": 61,
  "data": [],
  "status": "ok",
  "message": ""
}
```

Account

This represents an account used for posting to an accounting system.

```
GET /api/v2/account
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The name on the account.


- **`fullname`** *(string)*
  The full name on the account.


parentID
integer

The id of the parent account, if one exists.

sublevel
integer

The number of levels down the account tree that this one belongs.

- **`accountType`** *(string)*
  The type of this account.


Account example
```json
{
  "id": 31,
  "syncToken": 0,
  "name": "Accounts Payable",
  "fullname": "Accounts Payable",
  "parentId": null,
  "sublevel": 0,
  "accountType": "AccountsPayable"
}
```

Bins

Bins provide a way of managing the place for each item within a given location. Bins are available on Plus plans and Pro plans.

```
GET /api/v2/bins
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`number`** *(string)*
  The bin number.


location
reference

Refers to this bin's location.

sortOrder
integer

The order position (e.g., 1, 2, or 3) which this bin holds in the sequential numbering of bins. The minimum value is 0, the maximum 9999. The default is 0. Typically, sort order pertains to the order of bins in a warehouse.

Bin example
```json
{ 
    "id":3,
    "syncToken":0,
    "number":"B-9",
    "location":{ 
      "id":2,
      "name":"Warehouse"
    },
    "sortOrder":0,
  }
```

Channel

The sales channels configured for this account.

```
GET /api/v2/channel
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The channel name.


Channel example
```json
{ 
  "id":6,
  "syncToken":0,
  "name":"Catalog"
}
```

Class

This represents the class used for class tracking.

```
GET /api/v2/class
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The class name.


Class example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Class"
  }
```

Custom field

Custom fields allow additional data to be captured for object definitions and transactions.

```
GET /api/v2/customfield
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The name of the custom field.


- **`dataType`** *(string)*
  The type of the custom field. One of Text, Boolean, List, Number, TextArea, Date, or Money.


- **`showOn`** *(string)*
  Comma-separated list of the transactions on which this field is shown.


- **`listValues`** *(string)*
  Comma-separated list of value, if data type is set to List.


Custom field example
```json
{ 
  "id":31,
  "syncToken":0,
  "name":"Custom Field",
  "dataType":"Text",
  "showOn":"Builds, Work Orders",
  "listValues":null
}
```

Department

This represents the department used for department tracking.

```
GET /api/v2/department
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The department name.


Department example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Class"
}
```

Location

The defined locations for the account. The Companion Plan allows only one location.

```
GET /api/v2/location
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The location name.


- **`binTracking`** *(boolean)*
  True if location is bin tracked, false if not.


bins
array of bin references

The bins setup for this location, if bin tracking is enabled.

#### address
address object

The address for this location. See example for address fields.

- **`phone`** *(string)*
  The phone number for this location.


- **`email`** *(string)*
  The email for this location.


- **`company`** *(string)*
  The company for this location.


- **`contact`** *(string)*
  The contact for this location.


keys

Reserved for future use.

values

Reserved for future use.

Location example
```json
{ 
  "id":8,
  "syncToken":0,
  "name":"Warehouse",
  "binTracking":false,
  "bins":[ ],
  "address":{ 
    "line1":"123 Brew Lane",
    "line2":"",
    "line3":null,
    "line4":null,
    "line5":null,
    "city":"Arlington",
    "stateProvince":"TX",
    "postalCode":"77090",
    "country":""
  },
  "phone":"888-555-1212",
  "email":"dtest@sosinventory.com",
  "contact":"",
  "keys":null,
  "values":null
  }
```

Order stage

The stages through which an order proceeds to completion.

```
GET /api/v2/orderstage
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The order stage name.


Order stage example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Received"
  }
```

Payment method

Configured payment method types.

```
GET /api/v2/paymentmethod
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The payment method name.


Payment method example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Cash"
  }
```

Price tier

The configured price tiers. Available on Plus and Pro plans.

```
GET /api/v2/pricetier
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The price tier name.


percentDiscount
decimal

If using percentage discounts, the percentage applied for this price tier.

Price tier example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"20% discount",
    "percentDiscount": 20.00000
  }
```

Priority

The configured priority states.

```
GET /api/v2/priority
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The priority name.


Priority example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"High"
  }
```

Sales rep

The configured sales reps for this account.

```
GET /api/v2/salesrep
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`lastName`** *(string)*
  The sales rep's last name.


- **`firstName`** *(string)*
  The sales rep's first name.


Salesrep example
```json
{ 
    "id":17,
    "syncToken":0,
    "lastName":"Kerry",
    "firstName:"Jason"
  }
```

Ship method

The configured shipment methods for this account.

```
GET /api/v2/shipmethod
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The ship method name.


Ship method example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"USPS"
  }
```

Tax code

This represents the details of a tax code.

```
GET /api/v2/taxcode
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The tax code name.


salesTaxRate
decimal

The tax rate used on sales transactions.

purchaseTaxRate
decimal

The tax rate used on purchase transactions.

- **`isSalesTaxType`** *(boolean)*
  True if tax code is applicable to sales transactions, false if not.


- **`isPurchaseTaxType`** *(boolean)*
  True if tax code is applicable to purchasing transactions, false if not.


Tax code example
```json
{
  "id": 10,
  "syncToken": 0,
  "name": "20%",
  "salesTaxRate": 20.0000000000,
  "purchaseTaxRate": 0.0,
  "isSalesTaxType": true,
  "isPurchaseTaxType": false
}
```

Terms

The configured payment terms for this account.

```
GET /api/v2/terms
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The term name


Terms example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"30 days"
  }
```

Unit of measure

The configured units of measure for this account. Available on Plus and Pro plans.

```
GET /api/v2/uom
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The unit of measure name.


- **`abbreviation`** *(string)*
  The abbreviation used for this unit of measure.


Unit of measure example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Dozen",
    "abbreviation": "doz"
  }
```

User

The users that are configured for this account.

```
GET /api/v2/user
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The user's name


- **`email`** *(string)*
  The user's email address


User example
```json
{ 
  "id":1,
  "syncToken":0,
  "name":"Joe User",
  "email": "joeuser@gmail.com"
}
```

Warranty

The configured warranty settings for this account. Supported on Plus and Pro plans.

```
GET /api/v2/warranty
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The warranty name.


Warranty example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"1 Year"
  }
```

Work center

The configured work centers for this account. Available on Pro Plan only.

```
GET /api/v2/workcenter
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`name`** *(string)*
  The work center name.


Work center example
```json
{ 
    "id":1,
    "syncToken":0,
    "name":"Cut"
  }
```

Worker

The configured workers for this account. Available on Pro Plan only.

```
GET /api/v2/worker
```

id
integer

Unique identifier for this record.

syncToken
integer

Indicates the current version of this record.

- **`lastName`** *(string)*
  The worker's last name.


- **`firstName`** *(string)*
  The worker's first name.


Worker example
```json
{ 
    "id":1,
    "syncToken":0,
    "lastName":"Smith",
    "firstName:"John"
  }
```

^ top

---

