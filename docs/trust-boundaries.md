# Trust Boundaries

1. **Internet → WAF/CDN**  
   TLS 1.3, HSTS, bot management, geo/IP rate controls.

2. **WAF/CDN → App/API Tier**  
   mTLS between services (service mesh), JWT audience/issuer validation, strict ALB/ingress policies.

3. **App/API Tier → Core Banking**  
   Private subnets, HSM-backed keys, break-glass and JIT access patterns.

4. **Staff/Admin → Admin Portal**  
   PAW (Privileged Access Workstations), strong SSO, conditional access, JIT roles, approvals.
