"""
Saviynt EIC MCP Server — main entrypoint.

Mounts all 15 category sub-servers and exposes them as a single MCP server.
"""
from __future__ import annotations

from fastmcp import FastMCP

from saviynt_mcp.authentication           import mcp as authentication_mcp
from saviynt_mcp.identity_administration  import mcp as identity_administration_mcp
from saviynt_mcp.analytics                import mcp as analytics_mcp
from saviynt_mcp.access_request           import mcp as access_request_mcp
from saviynt_mcp.delegated_administration import mcp as delegated_administration_mcp
from saviynt_mcp.attestations             import mcp as attestations_mcp
from saviynt_mcp.campaigns                import mcp as campaigns_mcp
from saviynt_mcp.segregation_of_duties    import mcp as segregation_of_duties_mcp
from saviynt_mcp.password_reset           import mcp as password_reset_mcp
from saviynt_mcp.common_utilities         import mcp as common_utilities_mcp
from saviynt_mcp.dashboard                import mcp as dashboard_mcp
from saviynt_mcp.ldap                     import mcp as ldap_mcp
from saviynt_mcp.paa                      import mcp as paa_mcp
from saviynt_mcp.transport                import mcp as transport_mcp
from saviynt_mcp.policies                 import mcp as policies_mcp

# Root server
mcp = FastMCP("saviynt-eic")

# Mount all category servers under their own prefix
mcp.mount(authentication_mcp,           namespace="authentication")
mcp.mount(identity_administration_mcp,  namespace="identity_administration")
mcp.mount(analytics_mcp,               namespace="analytics")
mcp.mount(access_request_mcp,          namespace="access_request")
mcp.mount(delegated_administration_mcp, namespace="delegated_administration")
mcp.mount(attestations_mcp,            namespace="attestations")
mcp.mount(campaigns_mcp,               namespace="campaigns")
mcp.mount(segregation_of_duties_mcp,   namespace="segregation_of_duties")
mcp.mount(password_reset_mcp,          namespace="password_reset")
mcp.mount(common_utilities_mcp,        namespace="common_utilities")
mcp.mount(dashboard_mcp,               namespace="dashboard")
mcp.mount(ldap_mcp,                    namespace="ldap")
mcp.mount(paa_mcp,                     namespace="paa")
mcp.mount(transport_mcp,               namespace="transport")
mcp.mount(policies_mcp,                namespace="policies")


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
