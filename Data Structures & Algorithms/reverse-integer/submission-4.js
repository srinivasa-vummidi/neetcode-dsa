class Solution {
    /**
     * @param {number} x
     * @return {number}
     */
    reverse(x) {
       const num = x;
    const limit = 2**31;
    x = Math.abs(x);
    let rev = 0;
    while(x>0){
        const rem = x %10;
        rev = (rev*10) + rem;
        x = Math.floor(x/10);
    }
    rev = num < 0 ? -rev : rev

    if(rev < -limit || rev > limit-1) return 0
    return rev
    }
}
