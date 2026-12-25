# Renew the SSLs.com wildcard manually

Use the manual order and reissue process for this renewal. Review by
January 4 or at reissue if earlier. Keep ACME on the [watch list](#w-025-disposition).
The qualification questions below apply only if the provider launches it.

## Fleet renewal inventory

December 25. Apache key permissions on svmf were corrected from 0644
to 0600. Prior local access cannot be ruled out. Generate a fresh key
for the replacement. Verify a different public key from the old leaf
before distribution. Reconcile every consumer before revoking the prior
certificate. Do not use the old key as the source for a new issuance.

December 25. Review this inventory at reissue or January 4, whichever
comes first. The current leaf expires January 19, 2027 at 17:59:59 CST.
Confirm old-leaf overlap before ordering. A shortened overlap requires
a new rollout and recovery decision. Obtain the replacement leaf identity
from the reviewed issuance record. Verify key match, SANs, chain and
validity separately for each service. Never copy a running service key
as the renewal source.

| Consumer and owner | Installed location and scope | Evidence required after manual replacement |
| --- | --- | --- |
| [Apache on J1-SVMF](../../homelab-server-configs/Apache2/README.md#manual-wildcard-renewal) | /etc/ssl/local.theama.co/STAR_local_theama_co.crt, both Munin and ntpviz on 443 | [W-017 automation](../../homelab-server-configs/Apache2/README.md#automated-wildcard-replacement) keeps Apache direct. Validate both enabled sites, ACLs, HTML, graphs and both address families after graceful reload. |
| [Apprise sidecar](../../homelab-notification/apprise-api/docs/CONFIGURATION.md#replace-the-apprise-sidecar-certificate) on J1-SVMF | /etc/apprise-sidecar/certs/current/fullchain.pem, apprise-backend on 8443 | Verify backend SNI and health from both proxies. Preserve the authenticated edge. |
| [Netdata Parent](../../homelab-monitoring-observability/netdata/docs/OPERATIONS.md#verify-the-wildcard-handoff) on J1-SVMF | /etc/netdata/ssl/parent.pem, svmf on 19998 and 19999 | Verify dashboard upstream from both proxies and stream TLS and reconnection on all four Children. Review Child CA trust if issuer changes. |
| [Caddy HA](../../homelab-server-configs/Caddy/docs/OPERATIONS.md#certificates) on j1-svpihole00 and j1-svpihole0 | /etc/caddy/current/tls/fullchain.pem in each immutable release | Check node names, proxy VIP, Pi-hole admin, Nautobot, uptime, Netdata and Apprise. Check local health separately. Require both W-024 timer results. |
| [Webmin W-010 and W-015](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/WORK.md#next-action) on the same three hosts | /etc/webmin/miniserv.cert on each, port 10000 | Replace independently. Verify trusted LAN access, startup restrictions, disabled discovery and both families on each host. |
| Additional Webmin onboarding | j2-svpi4mf currently self-signed, j2-svntp and j2-svntp1 currently HTTP | Qualify the first wildcard installation separately. Never delay existing consumer renewal for these three additions. |

The fleet review covered eight Linux hosts. Three already have eight
independent wildcard installations. Apache has two vhosts sharing one
installation. The Pi 3 and Jetson have no identified wildcard endpoint.
The SVMF Orb listener uses another leaf. Reconcile /etc/ssl/local.theama.co
copies on both proxies with release preparation before changing them.
Check new consumers and aliases against current inventory before reissue.

1. Capture the served leaf and recovery source per consumer. Verify that
   both HA peers are healthy. Coordinate shared dependency windows.
2. Use the owner's guarded procedure for each backend separately. Keep
   monitoring and alerting available while another consumer changes.
   Check the edge after each backend. Update Caddy serially, standby
   first, then the other proxy after acceptance. Change Webmin serially.
3. Stop progression on identity, chain, access, continuity or health
   failure. Recover the affected service with its previous trusted pair
   under that operation's authority. Do not restore a revoked leaf.
4. Reconcile served identities, browser evidence, timers and outstanding
   old copies before retiring any recovery input. A compromised shared key
   requires coordinated replacement and revocation across all consumers.

## Start with the current order

1. Sign in to SSLs.com through your usual account. Open the active
   Sectigo order for `*.local.theama.co`. Record the exact product,
   validation class, plan end date, current leaf expiry and next
   reactivation date privately. Distinguish payment renewal from
   validation, issuance and installation of a replacement certificate.
2. Check which automation options the order actually offers. Compare the
   [SSL plan guide](https://www.ssls.com/knowledgebase/how-ssl-plans-work/),
   [renewal instructions](https://www.ssls.com/knowledgebase/how-to-renew-an-ssl-certificate/)
   and [automation announcement](https://www.ssls.com/blog/ssl-lifespans-are-getting-shorter-heres-whats-changing-and-whats-coming-to-keep-things-simple/).
   A rollout announcement or a feature in Sectigo Certificate Manager
   does not establish entitlement through SSLs.com.
3. Identify who controls public authoritative DNS for the validation name.
   Check existing public validation records and delegation for conflicts.
   Internal proxy DNS records do not establish public domain control.
   Do not change DNS or trigger issuance during research.

## Questions for SSLs.com support

Use the authenticated support channel if the order page leaves gaps.
Replace the product placeholder. Keep order identifiers private.

> I have an existing [product name] wildcard purchased through SSLs.com.
> I manage multiple Linux services behind my own reverse proxies.
> Which of the following are available today for my existing wildcard,
> and which require a different plan or additional fees?
>
> - Can I automate both reactivation during the plan and issuance after
>   paid renewal? How often must I repeat domain or organization validation?
> - Can I use an ACME client with a locally generated key? Please provide
>   the directory URL and instructions for obtaining account binding
>   credentials securely, if required. Is wildcard DNS validation supported?
> - Can a persistent CNAME automate validation and issuance for this
>   wildcard? What exact record is required, what scope does it delegate,
>   how do I revoke it, and can I submit a new CSR at each renewal?
> - Can I retrieve the leaf and intermediate chain automatically without
>   exporting my private key, installing a privileged agent, exposing an
>   internal service or moving traffic to your proxy?
> - If SSL Genie is the only option, does it support Caddy and Podman,
>   issuance without installation, restricted permissions and a documented
>   uninstall procedure? What data leaves the host?
> - What are the issuance limits, failure alerts and manual recovery
>   options? Does reissue invalidate the previous certificate immediately?
>   Please link the applicable product documentation.

Never send private keys, login secrets, DNS tokens or ACME binding secrets.
Keep support transcripts and account-specific answers outside Git.

## Decide what reduces work

| Option | Choose when |
| --- | --- |
| ACME | The plan covers wildcard issuance, restricted DNS validation and unattended retrieval with local key custody. |
| Automatic validation and issuance | It eliminates recurring validation with acceptable delegation and a workable certificate handoff. Confirm any remaining download steps. |
| SSL Genie | Review separately if it is the only supported option. Establish privilege, compatibility and key custody before considering installation. |
| Manual renewal | Retain if eligibility, cost, key handling or recovery remains unclear. |

Keep the existing proxy pair. Moving traffic to SSL Proxy would change
the architecture. Count remaining manual steps across all consumers,
including approval, rollout, reload, failure handling and expiry checks.

## Preserve deployment ownership

- The [edge Caddy pair](../../homelab-server-configs/Caddy/docs/OPERATIONS.md#certificates)
  uses a separate immutable certificate release.
- Check Apache, Webmin and [Netdata](../../homelab-monitoring-observability/netdata/docs/OPERATIONS.md#verify-the-wildcard-handoff)
  separately. Confirm the full consumer list before replacing a shared key.
- Include the commissioned [Apprise sidecar](../../homelab-notification/apprise-api/docs/CONFIGURATION.md#replace-the-apprise-sidecar-certificate)
  in every renewal. Verify the backend from both proxies independently
  of the client-facing certificate. W-024 owns the commissioning update.

Record the review date, eligibility, cost, validation method, remaining
manual work, recommendation and next review trigger below. Link the decision from the
[engineering change result](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/RESULT.md#w-025-provider-review).
Close W-025 after recording a decision and its basis. If the provider
cannot confirm support, retain manual renewal and state when to revisit.
Any implementation requires separate review and authority.

## Caddy reissue handoff

[W-016 stopped before activation](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#w-016-release-attempt)
on December 21 under the previous 30-day check. Aaron selected a
[one-day release minimum](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#w-016-certificate-lifetime).
Renewal remains independent while the leaf passes. Preserve the existing
warning schedule. Confirm reissue and revocation overlap before renewal.
Keep the January 4 review unless reissue occurs sooner.

## December 24 assessment

The initial interpretation of the announcement was incorrect. See the
[December 25 correction](#w-025-disposition). The [plan guide](https://www.ssls.com/knowledgebase/how-ssl-plans-work/)
alone cannot establish order terms. Prefer a single renewal client with
controlled distribution if these checks pass by January 4.

1. Aaron checks the order for the directory, account binding procedure,
   allowed names, client support, fee, renewal window, reissue limits
   and overlap before revocation. Keep binding material private.
2. Verify authoritative DNS access for the wildcard DNS-01 challenge.
   Public NS answers point to domaincontrol.com. The lookup did not
   establish a challenge delegation or permission to change records.
   Prefer restricted TXT updates or delegation to a controlled validation
   zone. Preserve concurrent TXT values and remove only owned records.
3. Before switching, separately qualify a non-production renewal if
   available, validation cleanup, protected key custody and serial
   installation. Verify the served chain, names, expiry and rollback on
   every consumer. Retain independent expiry monitoring.

No account access, issuance, DNS update or deployment in this assessment.
If any dependency remains uncertain on January 4, proceed with
[manual renewal](https://www.ssls.com/knowledgebase/how-to-renew-an-ssl-certificate/)
ahead of January 19. Revisit ACME once the missing evidence is available.

## Qualification evidence

December 24. Aaron approved ACME qualification. Public DNS over HTTPS
returned no CAA answer at the apex and NXDOMAIN for the local parent
and challenge CNAME and NS lookups. Direct resolver queries were refused.
These observations establish neither write access nor a delegation.
Recheck authoritative answers and effective CAA before a live trial.

The workstation has no installed Certbot. Inspection of the Ubuntu
python3-certbot 2.9.0 package, verified against the APT digest, confirmed
custom directory selection, external account binding, DNS-01 hooks,
cleanup and deploy hooks. This is source qualification only. See the
[client guide](https://eff-certbot.readthedocs.io/en/stable/using.html).
The provider index returned a browser challenge. The public announcement
cannot identify this order's directory or test service.

| Gate | Evidence needed |
| --- | --- |
| Provider | Order-specific client support, directory, binding method, wildcard coverage, fee, reissue limits, renewal window and old-leaf overlap. Confirm whether a test endpoint exists. |
| DNS | Verify restricted TXT access or a delegated challenge zone. Observe public propagation and selective cleanup with an unrelated TXT value preserved. |
| Renewal | Use a private test account and protected local key. Prove a second unattended validation and recovery from a failed challenge. Confirm no failed renewal can replace the active certificate. |
| Distribution | Stage a versioned chain and key. Verify key match, SANs, dates and trust before serial installation. Verify both address families, individual backends, service health and restoration before the next consumer. |

Keep account binding and DNS secrets outside command arguments, logs
and Git. A renewal hook may stage a candidate. It must not bypass
the service release procedures. Retain the prior release while valid.
Webmin and Docs retain portfolio-20261224-review qualification and certsrc
receipts through the renewal decision. No registration, DNS edit,
issuance or installation occurred.

## W-025 disposition

December 25. Aaron selected manual renewal. W-025 is decided. SSLs.com
advertised December 2026 availability, but we have no confirmation of
public rollout or eligibility for this order. Stop active ACME work.

Docs owns the watch. At each manual renewal review or on a provider
release notice, check for public instructions and an account-specific
directory and binding procedure. Reopen qualification only with evidence
of wildcard support for this plan. DNS access and any live trial remain
separate decisions. Return changes to [AC-013](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md#service-handoffs).
