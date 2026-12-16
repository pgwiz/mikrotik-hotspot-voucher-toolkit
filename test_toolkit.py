from voucher_toolkit import generate_voucher, validate_plan
def test_voucher(): assert generate_voucher().startswith('HS-') and len(generate_voucher())==11
def test_plan(): assert validate_plan({'price_ksh':50,'duration_minutes':60})['valid']
