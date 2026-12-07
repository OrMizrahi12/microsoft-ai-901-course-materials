# Key safety card: keys, sign-in, roles, managed identity and Key Vault

## The decision rule

> **Takes a sign-in:** give the identity a role, no key.
> **Only a key:** keep the key in Azure Key Vault, and let the app read it at startup with its managed identity.

Ask one question first: **Does the service accept a sign-in?**

| Option | What it is | When to use it | What happens when someone leaves or a secret leaks |
|---|---|---|---|
| **API key** | A secret text string checked at the endpoint; carries no caller name. | Only when the service does not accept a sign-in (for example, an external booking service that takes only a key). | Anyone holding a copy gets access. You must regenerate the key and update every app and file that uses it. |
| **Microsoft Entra ID** | Azure's sign-in service that verifies who is asking (a person or an app) inside your organization's **tenant**. | Whenever the service accepts a sign-in (such as Azure OpenAI / Foundry models and agents). | Each caller gets a short-lived pass naming who is asking — no static secret to copy or paste. |
| **Role-based access control (RBAC)** | Named roles (such as **Foundry User**) assigned to identities on a resource, defining exactly what they may do. | Always paired with Microsoft Entra ID sign-in (for people and for apps). | Remove one person's or app's role: only their requests stop, everyone else keeps working, and no file changes. |
| **Managed identity** | An identity Azure gives to an app or resource running in Azure so it can sign in with no key and no password. | Any app running inside Azure (for example, a night-line app with no person at a computer). | Remove its role on the target resource; no key exists to leak or rotate. |
| **Azure Key Vault** | An Azure service that stores keys and passwords and hands them out only to identities with permission. | Whenever an app must call a service that accepts only a key. | The key sits in one place (never in code, `.env` uploads, shared files, or screens). Rotate it once in Key Vault. |

## Where keys belong — and where they never belong

- **Never** in source code (`.py`, `.js`, notebooks).
- **Never** in a file you share, email, upload, or commit to Git.
- **Never** on a screen, in a screenshot, or revealed with **Show Keys**.
- **Local learning only:** in a gitignored `.env` file on your own computer, never shared.
- **Production / shared apps that must use a key:** stored once in **Azure Key Vault**, read at startup by the app's **managed identity** (which holds a role on the vault).

## If a key gets out

1. Open **Azure portal** -> your Foundry resource -> **Keys and Endpoint**.
2. Click **Regenerate Key1** (or **Key2**) and confirm **Yes**.
3. Replace the old key with the new one in every place that still uses it.
4. **Why two keys exist:** move live apps to **KEY 2** before regenerating **KEY 1** so nothing has to go down while you rotate.

## Microsoft's four-step Key Vault chain

1. The app calls the service's endpoint.
2. The request carries the key that the service requires.
3. That key is stored in **Azure Key Vault** (never in code or a shared file).
4. The app reads the key from the vault using its **managed identity** and its role on the vault.

## Five terms to remember for AI-901

- **Microsoft Entra ID** — Azure's sign-in service.
- **Tenant** — Your organization's space in Entra ID.
- **Role-based access control (RBAC)** — A role says what an identity is allowed to do.
- **Managed identity** — An app's own identity in Azure (no key, no password).
- **Azure Key Vault** — Stores keys and hands them only to allowed identities.
