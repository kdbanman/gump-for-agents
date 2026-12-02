/* Graph stepper for the audit of the C rows of the signals ledger (research/audit/REVIEW-signals-c-rows.md).
   A state is n bytes (0/1) followed by one sentinel byte that is always 0; nb[12*i + k] is the index of the k-th
   neighbour of site i (n = "no such site: dead").  birth and surv are bit masks over the neighbour count
   (gump, B45/S345: birth = 0x30, surv = 0x38).  Build: cc -O2 -shared -fPIC -o gstep.so gstep.c            */
#include <stdint.h>

void gstep(const uint8_t *s, uint8_t *o, const int32_t *nb, int n, int birth, int surv)
{
    for (int i = 0; i < n; i++) {
        const int32_t *p = nb + 12 * i;
        int c = 0;
        for (int k = 0; k < 12; k++) c += s[p[k]];
        o[i] = (uint8_t)(((s[i] ? surv : birth) >> c) & 1);
    }
    o[n] = 0;
}
