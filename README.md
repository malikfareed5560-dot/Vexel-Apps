# Vexel Apps TV Remotes

The Android remote landing page, brand artwork, and three draft policies. The generated site lives in `docs/`.

## Build and preview

Run `python3 build.py` to regenerate the four HTML pages. Their markup and text are in `build.py`. The stylesheet and images live in `docs/assets/`.

Run `python3 -m http.server --directory docs 8000` and open <http://localhost:8000/>.

## Publish with GitHub Pages

In the GitHub repository, open **Settings → Pages**. Select **Deploy from a branch**, select the `main` branch, choose **/docs**, and save. Once the deployment finishes, GitHub shows the site URL in Pages settings.

For a Namecheap domain, verify the domain in your GitHub account or organization Pages settings first. Then set the repository's **Custom domain**. At the authoritative DNS provider, create the corresponding records.

| Use case | Type | Host | Value |
| --- | --- | --- | --- |
| Remote site on `remotes.example.com` | CNAME | `remotes` | `malikfareed5560-dot.github.io` |
| Site on `example.com` | A (four records) | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| Pair the root domain with `www.example.com` | CNAME | `www` | `malikfareed5560-dot.github.io` |

If Namecheap hosts your DNS, edit the records in **Domain List → Manage → Advanced DNS**. Keep the verification TXT record. After GitHub passes its DNS check and issues the certificate, enable **Enforce HTTPS**.

The policy pages contain review drafts. Confirm the publisher's app data, ad settings, and billing terms before using the URLs in store listings.

- [GitHub Pages custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
- [GitHub Pages domain verification](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)
- [Namecheap GitHub Pages instructions](https://www.namecheap.com/support/knowledgebase/article.aspx/9645/2208/how-do-i-link-my-domain-to-github-pages/)
