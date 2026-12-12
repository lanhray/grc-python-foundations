# Ex 02: MFA gap finder
# Control: MFA enforcement (SOC 2 CC6.1, ISO 27001 A.8.5 Secure authentication)
all_users = ["ada", "ben", "cara", "dev", "eli"]
mfa_enabled = ["ada", "ben", "eli"]

def find_mfa_gaps(all_users, mfa_enabled):
    gaps = []
    for user in all_users:
        if user not in mfa_enabled:
            gaps.append(user)
    return gaps

gaps = find_mfa_gaps(all_users, mfa_enabled)
print ("Users without MFA enabled:")
for user in gaps:
    print("_", user)

print (f"{len(gaps)} of {len(all_users)} user lack MFA enforcement.")

coverage = (len(all_users) - len(gaps)) / len(all_users) * 100
print (f"MFA coverage: {coverage:.0f}%")
