class Solution {
    /**
     * @param {number} x
     * @return {number}
     */
    reverse(x: number): number {
        const num = x;
        const k = num < 0 ? -1 : 1
        x = Math.abs(x);
        let rev = 0;
        const limit = Math.pow(2, 31);

        while (x > 0) {
            const rem = x % 10;
            if (
                (rev > limit / 10 ||
                    (rev == limit / 10 && rem > 7) || (rev < -limit / 10 ||
                        (rev == -limit / 10 && rem < -8)))
            )
                return 0;
            rev = (rev * 10) + rem;
            x = Math.floor(x / 10);
        }

        rev = rev * k;
        return rev;
    }
}
