import secrets, string
def generate_voucher(prefix="HS", length=8):
    alphabet="ABCDEFGHJKMNPQRSTUVWXYZ23456789"
    return prefix+"-"+"".join(secrets.choice(alphabet) for _ in range(length))
def validate_plan(plan):
    errors=[]
    if plan.get("price_ksh",0)<=0: errors.append("price_ksh must be > 0")
    if plan.get("duration_minutes",0)<=0: errors.append("duration_minutes must be > 0")
    if plan.get("data_mb") is not None and plan["data_mb"]<=0: errors.append("data_mb must be > 0")
    return {"valid": not errors, "errors": errors}
