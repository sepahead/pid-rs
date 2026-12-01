"""Independent digit-allocation bounds for the fixed original count input grammar."""
from hashlib import sha256
import json

CAP = 2**22
TOTAL_LIMIT = 2**8192 - 1


def require(value, message):
    if not value:
        raise ValueError(message)


def smallest_total(rows, lengths_sum):
    digits, extra = divmod(lengths_sum, rows)
    require(digits >= 1, 'each positive count has one or more digits')
    return (rows + 9*extra) * 10**(digits-1)


def exact_digit_budget(rows, maximum_total=TOTAL_LIMIT):
    q = len(str(maximum_total // rows))
    base = 10**(q-1)
    extra = (maximum_total - rows*base) // (9*base)
    require(0 <= extra < rows, 'admitted digit allocation')
    digits = rows*q + extra
    require(smallest_total(rows, digits) <= maximum_total < smallest_total(rows, digits+1), 'both sides of exact integer bound')
    return digits


def raw_max(rows, count_budget=None, tokens=64, token_bytes=128):
    total_digits = exact_digit_budget(rows) if count_budget is None else count_budget
    state = 1 + tokens*(3+token_bytes)
    return 168 + rows*(50+4*state) + total_digits


def brute_digit_bound(r, n):
    valid=[(0,0)]
    for _ in range(r):
        valid=[(total+c, digits+len(str(c))) for total,digits in valid for c in range(1, n-total+1)]
    return max(d for total,d in valid if total<=n)


def main():
    # Brute force every ordered positive composition through small limits, including decimal carries.
    trials=0
    for r in (1,2,3):
        for n in (r,9,10,11,19,20,21,29,30):
            if n>=r:
                require(brute_digit_bound(r,n)==exact_digit_budget(r,n),'small composition census'); trials+=1
    counts=range(1,1025)
    rows=[{'r':r,'longest_before_file_cap':raw_max(r),'maximum_all_counts_one':raw_max(r,r),
           'min_complete_size':168+71*r} for r in counts]
    zero=next(row['r'] for row in rows if row['longest_before_file_cap']>=CAP)
    one=next(row['r'] for row in rows if row['maximum_all_counts_one']>=CAP)
    require((zero,one)==(117,125),'independent endpoint thresholds')
    require(all(raw_max(r,tokens=1)<CAP and raw_max(r,token_bytes=1)<CAP for r in counts),'all-single-token or all-one-character restrictions')
    print(json.dumps({'total_bound_bits':8192,'byte_cap':CAP,'small_exhaustive_count_digit_cases':trials,
      'all_1024_row_counts_envelope_sha256':sha256(json.dumps(rows,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
      'raw_wire_length_formula':'168 + r*(50+4*(1+k*(3+t))) + D, when all four states have k tokens of t bytes and D is the sum of decimal count digits',
      'first_row_count_unrestricted':zero,'first_row_count_when_all_counts_equal_one':one,
      'coarse_individual_only_bound_at_116':168+116*(1+36056),'sharp_global_digit_bound_selected_rows':{r:rows[r-1] for r in (1,116,117,124,125,130,1024)},
      'if_all_states_have_one_token_largest_pre_cap':max(raw_max(r,tokens=1) for r in counts),
      'if_all_tokens_have_one_byte_largest_pre_cap':max(raw_max(r,token_bytes=1) for r in counts),
      'using_only_the_syntactic_4096_digit_cap_first_possible':next(r for r in counts if raw_max(r,4096*r)>=CAP),
      'note':'Maximum raw lengths in this census omit the complete-file byte cap but retain all other original domain limits. The loose syntax-only comparison omits the total-count limit and gives no admissible witness.'},indent=2,sort_keys=True))


if __name__=='__main__':
    main()
