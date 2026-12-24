class Solution:

  def reverse(self, x: int) -> int:
    if x >= 0:
      ans = int(str(x)[::-1])
    else:
      ans = -1 * int(str(abs(x))[::-1])

    # Now this check will actually run!
    if ans < -(2**31) or ans > 2**31 - 1:
      return 0

    return ans