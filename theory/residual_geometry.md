# Residual geometry

For a fixed input, let \(F:\mathbb R^d\to\mathbb R^d\) and \(u\sim N(0,I)\). Assume the differentiability, integrability and boundary conditions needed for Gaussian integration by parts and differentiation under the expectation.

## Gaussian identities

\[
P_a(z)=E[F(z+au)],\qquad G_a(z)=a^{-1}E[F(z+au)u^\top]=E[J(z+au)].
\]

Componentwise, \(a^{-1}E[F_i(z+au)u_j]=E[\partial_jF_i(z+au)]\). The Hadamard estimator used by the original implementation is therefore the diagonal of \(G_a\), not an estimator of its smallest singular value. If the smoothed Jacobian converges to the local Jacobian as \(a\to0\), its diagonal converges accordingly.

For \(A=I_2\), \(B=\begin{pmatrix}1&1\\1&1\end{pmatrix}\), and \(p=(1,-1)^\top\), the affine residuals \(Az+p\) and \(Bz+p\) have identical original population detector values at zero for every positive scale. Yet their minimum singular values are 1 and 0, respectively. The scalar full-gradient interpretation does not extend to the implemented Hadamard estimator.

## Antithetic factorization

With \(k\) independent Gaussian directions stored in the rows of \(U\), define \(S_{i,:}=[F(z+au_i)-F(z-au_i)]^\top/(2a)\). Then \(\widehat G=S^\top U/k\), and \(\widehat P\) is the mean of the paired residuals. For \(U^\top=QR\) (reduced QR), \(\widehat G=H Q^\top\) with \(H=S^\top R^\top/k\). The factorization requires \(2k\) residual evaluations and avoids a dense square matrix for \(k<d\). Storage is \(O(dk+k^2)\), and QR and reduced SVD cost \(O(dk^2)\) when \(k\le d\), in addition to the residual evaluations. The estimator has rank at most \(k\); it is not a certificate of invertibility or conditioning of the full Jacobian.

## Regularized local correction

For positive damping \(\mu\), minimize \(\|\widehat P+\widehat G\Delta\|_2^2+\mu\|\Delta\|_2^2\). The unique minimizer belongs to the range of \(Q\): write \(\Delta=Qw\), since a component orthogonal to that range cannot improve the residual and increases the penalty. If \(H=L\operatorname{diag}(s)V^\top\), then

\[
w=-V\operatorname{diag}\left(\frac{s}{s^2+\mu}\right)L^\top\widehat P.
\]

This is an exact solution for the sampled model, not the original nonlinear residual. Report both the step norm and predicted residual. The step norm alone is insufficient: for a singular model and a residual orthogonal to its range, the step can be zero while the residual remains large. A candidate objective and acceptance rule must be validated independently. No global convergence or basin guarantee is implied.

## Historical implementation

The archived continuation loop uses the final scale and refinement iteration limit in every stage. Version 1.1 changes only those two arguments, retaining the original refinement, detector and acceptance behavior. Different refinement settings are a separate experimental factor. Historical provenance remains unresolved.
