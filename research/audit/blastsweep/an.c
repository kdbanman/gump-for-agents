/* an (research/audit/blastsweep): ruin statistics from the front files of sw.c.
 *
 *  an front A HZ T0A T0B MODE FILE...     one front.  For every lane, cycle and start t0 in [T0A, T0B] that passes MODE:
 *        depth = max over t0 <= t < tau of (r_t0 - r_t), tau = the first t > t0 with r_t >= r_t0 + A, looked for up to
 *        t0 + HZ (a start not decided by then is "censored": its depth so far is counted and it is reported).
 *        A = 0: no barrier, depth = r_t0 - min over [t0, t0+HZ].
 *        MODE 0: every start.  1: ladder starts, r_t0 > max of r over the 10 generations before.  2: r_t0 < r_(t0-1).
 *             3: r_t0 > r_(t0-1).  4: r_t0 = r_(t0-1).  5: the first start only (t0 = T0A; the fresh cut if T0A = 0).
 *  an pair  A HZ T0A T0B MODE FILE...     front files; lanes (2m, 2m+1) of a cycle are the two ends of a band of
 *        width w_t = -(r1_t + r2_t): depth = max of (w_t - w_t0) before w_t <= w_t0 - A.   MODE must be 0.
 *  an band  A HZ T0A T0B MODE FILE...     band files; w_t = B_t - A_t; lanes with a 255 in the window are skipped
 *        and reported (third number).  MODE must be 0.
 *  an onegen T0A T0B FILE...              front files: histogram of one-generation retreats r_t - r_(t+1) and the
 *        mean and variance of the increment over lags 1 and 20.
 * Output: "HIST file group nstart ncens nskip c_0 ... c_40": c_d = starts of depth exactly d (40 = 40 or more);
 *        group = lane mod 16.  REC must be >= T0B + HZ.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define NLANE 512
#define NG 16
#define DMAX 40
int main(int argc, char **argv) {
  if (argc < 2) return 1;
  const char *mode = argv[1];
  if (!strcmp(mode, "onegen")) {
    int T0A = atoi(argv[2]), T0B = atoi(argv[3]);
    double h[64] = {0}, n1 = 0, s1 = 0, q1 = 0, n20 = 0, s20 = 0, q20 = 0;
    for (int fi = 4; fi < argc; fi++) {
      FILE *f = fopen(argv[fi], "rb"); if (!f) { perror(argv[fi]); return 1; }
      int32_t hdr[16]; if (fread(hdr, sizeof hdr, 1, f) != 1 || hdr[0] != 0x53570001) { fprintf(stderr, "bad file\n"); return 1; }
      int REC = hdr[10];
      uint8_t *rec = malloc((size_t)(REC + 1) * NLANE);
      while (fread(rec, (size_t)(REC + 1) * NLANE, 1, f) == 1)
        for (int lane = 0; lane < NLANE; lane++) for (int t = T0A; t <= T0B && t + 20 <= REC; t++) {
          int d = (int)rec[(size_t)(t + 1) * NLANE + lane] - (int)rec[(size_t)t * NLANE + lane];
          int d20 = (int)rec[(size_t)(t + 20) * NLANE + lane] - (int)rec[(size_t)t * NLANE + lane];
          n1++; s1 += d; q1 += (double)d * d; n20++; s20 += d20; q20 += (double)d20 * d20;
          if (d < 0) h[-d > 63 ? 63 : -d]++; else h[0]++;
        }
      free(rec); fclose(f);
    }
    printf("ONEGEN n %.0f speed %.5f var1 %.5f var20/20 %.5f\n", n1, s1 / n1, q1 / n1 - (s1 / n1) * (s1 / n1), (q20 / n20 - (s20 / n20) * (s20 / n20)) / 20);
    double c = 0;
    for (int d = 63; d >= 1; d--) { c += h[d]; if (c > 0) printf("RETREAT>= %d %.0f %.4e\n", d, c, c / n1); }
    return 0;
  }
  if (argc < 8) return 1;
  int A = atoi(argv[2]), HZ = atoi(argv[3]), T0A = atoi(argv[4]), T0B = atoi(argv[5]), MODE = atoi(argv[6]);
  int kind = !strcmp(mode, "front") ? 0 : !strcmp(mode, "pair") ? 1 : !strcmp(mode, "band") ? 2 : -1;
  if (kind < 0) return 1;
  for (int fi = 7; fi < argc; fi++) {
    FILE *f = fopen(argv[fi], "rb"); if (!f) { perror(argv[fi]); return 1; }
    int32_t hdr[16]; if (fread(hdr, sizeof hdr, 1, f) != 1) { fprintf(stderr, "short file\n"); return 1; }
    if (hdr[0] != (kind == 2 ? 0x53570002 : 0x53570001)) { fprintf(stderr, "%s: wrong kind of file\n", argv[fi]); return 1; }
    int REC = hdr[10], NS = hdr[15];
    if (T0B + HZ > REC) { fprintf(stderr, "REC too short\n"); return 1; }
    int nrow = kind == 2 ? 2 : 1;
    size_t bs = (size_t)(REC + 1) * nrow * NLANE;
    uint8_t *rec = malloc(bs);
    int *w = malloc(sizeof(int) * (REC + 1));
    double hist[NG][DMAX + 1], nst[NG], ncen[NG], nskip[NG];
    memset(hist, 0, sizeof hist); memset(nst, 0, sizeof nst); memset(ncen, 0, sizeof ncen); memset(nskip, 0, sizeof nskip);
    while (fread(rec, bs, 1, f) == 1) {
      int nl = kind == 1 ? NLANE / 2 : NLANE;
      for (int u = 0; u < nl; u++) {
        int grp = u % NG, bad = 0;
        /* w_t: the coordinate whose DEcrease is the ruin direction for a front; for bands the sign is flipped below */
        if (kind == 0) for (int t = 0; t <= REC; t++) w[t] = rec[(size_t)t * NLANE + u];
        else if (kind == 1) for (int t = 0; t <= REC; t++) w[t] = (int)rec[(size_t)t * NLANE + 2 * u] + (int)rec[(size_t)t * NLANE + 2 * u + 1];
        else for (int t = 0; t <= REC; t++) {
          int a = rec[(size_t)t * 2 * NLANE + u], b = rec[(size_t)t * 2 * NLANE + NLANE + u];
          if (t >= T0A && t <= T0B + HZ && (a == 255 || b == 255)) bad = 1;
          w[t] = -(b - a);                    /* minus the width: decreases when the band widens */
        }
        if (bad) { nskip[grp]++; continue; }
        if (kind == 0 && w[T0B + HZ] >= NS - 3) { nskip[grp]++; continue; }   /* front at the far end: skip the lane */
        for (int t0 = T0A; t0 <= T0B; t0++) {
          if (MODE == 1) { int ok = t0 >= 10; for (int t = t0 - 10; ok && t < t0; t++) if (w[t] >= w[t0]) ok = 0; if (!ok) continue; }
          else if (MODE == 2) { if (t0 < 1 || !(w[t0] < w[t0 - 1])) continue; }
          else if (MODE == 3) { if (t0 < 1 || !(w[t0] > w[t0 - 1])) continue; }
          else if (MODE == 4) { if (t0 < 1 || !(w[t0] == w[t0 - 1])) continue; }
          else if (MODE == 5) { if (t0 != T0A) continue; }
          int r0 = w[t0], mn = r0, dec = (A == 0);
          for (int t = t0 + 1; t <= t0 + HZ; t++) {
            if (A > 0 && w[t] >= r0 + A) { dec = 1; break; }
            if (w[t] < mn) mn = w[t];
          }
          int d = r0 - mn; if (d > DMAX) d = DMAX;
          hist[grp][d]++; nst[grp]++; if (!dec) ncen[grp]++;
        }
      }
    }
    for (int gI = 0; gI < NG; gI++) {
      printf("HIST %s %d %.0f %.0f %.0f", argv[fi], gI, nst[gI], ncen[gI], nskip[gI]);
      for (int d = 0; d <= DMAX; d++) printf(" %.0f", hist[gI][d]);
      printf("\n");
    }
    free(rec); free(w); fclose(f);
  }
  return 0;
}
