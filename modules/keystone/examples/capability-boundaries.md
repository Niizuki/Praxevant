# Capability boundary examples

Informative examples illustrating [Keystone](../README.md) decisions in practice.

## 1. Engine vs shared utility vs thin wrapper

Suppose an invoicing application parses vendor PDFs and formats outbound bills:

- **Coherent engine (`Billing.Formatting`):** Takes typed domain invoice objects, validates template slot requirements (`KEYSTONE-ARTIFACT-TYPES`, `KEYSTONE-ARTIFACT-CHECK`), and renders PDFs. A third-party PDF SDK lives inside it so callers depend on stable domain outcomes, not vendor exceptions (`KEYSTONE-ENGINE`, `KEYSTONE-BUILD-OR-ADOPT`).
- **Trap (pass-through wrapper):** A `PdfSdkAdapter` exposing identical `CreateDocument`, `AddTextBox`, and `SetFont` methods as the underlying library adds a second API to maintain with zero domain policy (`KEYSTONE-BUILD-OR-ADOPT`).
- **Generic bucket (`Helpers/`):** Putting both VAT rounding and temporary S3 filename helpers in `Shared/Helpers` creates unowned code nobody retires (`FOLIO-DOMAIN`); VAT rounding belongs in the billing engine, while filename sanitization sits in a small storage-key primitive with its own contract and tests (`KEYSTONE-DEPENDENCY`).

## 2. Whole-space typed ID migration (`KEYSTONE-TYPES`)

If invoices and orders both use raw 64-bit integer IDs, swapping `invoiceId` and `orderId` compiles silently:

- **Do not** wrap `InvoiceId` only inside `Billing` while API DTOs, background jobs, and UI state still pass raw integers and unwrap/rewrap at every boundary.
- **Do** migrate one whole identity space (`InvoiceId`) at once across every layer: parse strings/integers at the HTTP/CLI/storage seam into `InvoiceId`, reject malformed IDs at entry (`FOUNDATION-REFUSE`), keep `InvoiceId` end-to-end inside application code, and serialize back only at outbound boundaries. Leave `OrderId` for its own separate change unless both touch the same seam.
