# Practice question (04-05)

## Scenario

Juniper Air moves the desk's chat app into Azure, so that it answers the night line with nobody at a computer. `desk-chat` accepts a sign-in, and Priya wants no key that the app could leak.

## Question

How should the app prove that it may ask `desk-chat`?

- **A.** Keep key 1 in the app's `.env` file and upload it with the code.
- **B.** Give the app a managed identity, and give that identity a role on `juniper-desk-rmtq`.
- **C.** Sign in as Alex once inside the app, and let it keep using Alex's sign-in.
- **D.** Switch the app to key 2, and keep key 1 for the desk team.

---

## Answer and explanation

**Correct answer: B.**

- **Why B is right:** Because the app runs inside Azure and `desk-chat` accepts a sign-in, Azure can give the app its own **managed identity** in Microsoft Entra ID so it signs in with no key and no password. Giving that identity a role (such as **Foundry User**) on `juniper-desk-rmtq` lets it call `desk-chat`, and removing that role stops this app alone without affecting anyone else.
- **Why A is wrong:** An API key is not tied to one user or machine — anyone who gets a copy can send requests billed to Juniper Air. Uploading `.env` with the code spreads the key to every copy of the code, and rotating the key stops the app until someone updates the file.
- **Why C is wrong:** Using a person's sign-in makes the app act as Alex with everything Alex is allowed to do, and the night-line app would break as soon as Alex's sign-in expires or Alex leaves the team. An app running in Azure should use its own identity.
- **Why D is wrong:** Key 2 is the exact same kind of shared secret text as Key 1 — anyone holding it can still call the endpoint. Azure provides two keys so apps can switch to one key while the other is regenerated, not because Key 2 is safer.
