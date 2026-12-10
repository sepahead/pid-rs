use pid_core::stable::preprocessing::{ConstantColumnPolicy, Standardizer};
use pid_core::MatRef;

#[test]
fn adjacent_training_values_keep_their_midpoint_on_held_out_rows() {
    let high = 2_f64.powi(53);
    for sign in [1.0, -1.0] {
        let training = [sign * (high - 1.0), sign * high];
        let rows = MatRef::new(&training, 2, 1).unwrap();
        let fit = Standardizer::fit(rows, ConstantColumnPolicy::Error).unwrap();

        assert_eq!(fit.mean(), &[sign * high]);
        assert_eq!(fit.inv_std().unwrap(), [2.0]);
        let scores = fit.transform(rows).unwrap();
        assert_eq!(scores.as_ref().as_slice(), &[-sign, sign]);

        let held_out = [sign * (high + 2.0)];
        let scores = fit
            .transform(MatRef::new(&held_out, 1, 1).unwrap())
            .unwrap();
        assert_eq!(scores.as_ref().as_slice(), &[sign * 5.0]);
    }
}

#[cfg(feature = "experimental-pipelines")]
#[test]
fn scalar_bootstrap_spread_tracks_the_multiplicities_of_adjacent_values() {
    use pid_core::experimental::pipelines::{
        block_bootstrap, BlockLengthSelection, BootstrapConfig, BootstrapReplicateStatus,
        ResamplingValidityDeclaration, StatisticCallbackDeclaration,
    };
    use pid_core::ResourceEstimate;

    let high = 2_f64.powi(53);
    let data = [high - 1.0, high];
    let cfg = BootstrapConfig::new(
        16,
        1,
        42,
        0.05,
        ResamplingValidityDeclaration::independent_rows(BlockLengthSelection::FixedAPriori),
    )
    .unwrap();
    let result = block_bootstrap(
        &data,
        &cfg,
        StatisticCallbackDeclaration::scalar(ResourceEstimate::ZERO),
        |rows| Ok(rows[0]),
    )
    .unwrap();
    let mut high_count = 0;
    for replicate in &result.replicates {
        let BootstrapReplicateStatus::Complete { value } = replicate.status else {
            panic!("expected a complete scalar bootstrap replicate");
        };
        assert!(data.contains(&value));
        high_count += usize::from(value == high);
    }
    let count = result.replicates.len();
    assert!(high_count > 0 && high_count < count);
    // For unit-spaced values with multiplicities k and B-k, the exact sample
    // variance is k(B-k)/(B(B-1)). This reference never subtracts the rounded mean.
    let expected =
        ((high_count * (count - high_count)) as f64 / (count * (count - 1)) as f64).sqrt();
    let spread = result.summary.unwrap().resample_standard_deviation;
    assert!((spread - expected).abs() <= f64::EPSILON * expected);
}

#[test]
fn pca_projects_adjacent_values_about_the_fitted_midpoint() {
    use pid_core::stable::preprocessing::PcaProjector;

    for high in [1.0_f64, 2_f64.powi(53)] {
        let low = f64::from_bits(high.to_bits() - 1);
        let step = high - low;
        for sign in [1.0, -1.0] {
            let training = [sign * low, sign * high];
            let fit = PcaProjector::fit(MatRef::new(&training, 2, 1).unwrap(), 1).unwrap();
            let held = [training[0], training[1], sign * (high + 2.0 * step)];
            let actual = fit.transform(MatRef::new(&held, 3, 1).unwrap()).unwrap();
            let direction = fit.components()[0];
            assert!((direction.abs() - 1.0).abs() <= 8.0 * f64::EPSILON);
            for (&score, offset) in actual.as_ref().as_slice().iter().zip([-0.5, 0.5, 2.5]) {
                let expected = sign * step * offset * direction;
                assert!((score - expected).abs() <= 64.0 * f64::EPSILON * expected.abs());
            }
        }
    }
}

#[cfg(feature = "experimental-pipelines")]
#[test]
fn pls_preserves_adjacent_predictors_and_targets_in_affine_predictions() {
    use pid_core::experimental::pipelines::PlsProjector;
    let labels = [-1.0, 1.0];
    let labels = MatRef::new(&labels, 2, 1).unwrap();
    for high in [1.0_f64, 2_f64.powi(53)] {
        let low = f64::from_bits(high.to_bits() - 1);
        for sign in [1.0, -1.0] {
            let inputs = [sign * low, sign * high];
            let rows = MatRef::new(&inputs, 2, 1).unwrap();
            let fit = PlsProjector::fit(rows, labels, 1).unwrap();
            let held = [inputs[0], inputs[1], sign * (high + 2.0 * (high - low))];
            let held_rows = MatRef::new(&held, 3, 1).unwrap();
            let predicted = fit.predict(held_rows).unwrap();
            for (&actual, expected) in predicted.as_ref().as_slice().iter().zip([-1.0, 1.0, 5.0]) {
                assert!((actual - expected).abs() <= 32.0 * f64::EPSILON * expected.abs());
            }
            let coefficient = fit.coefficients().unwrap().as_ref().row(0)[0];
            let expected = 2.0 / (inputs[1] - inputs[0]);
            assert!((coefficient - expected).abs() <= 16.0 * f64::EPSILON * expected.abs());
            // The input and fitted means also cancel exactly far outside the training range.
            let identity = PlsProjector::fit(rows, rows, 1).unwrap();
            let distant = [-2.0, -1.0, 0.0, 1.0, 2.0];
            let eval = MatRef::new(&distant, distant.len(), 1).unwrap();
            assert_eq!(identity.predict(eval).unwrap().as_ref().as_slice(), distant);
            let inverse = PlsProjector::fit(labels, rows, 1).unwrap();
            assert_eq!(inverse.predict(labels).unwrap().as_ref().as_slice(), inputs);
        }
    }
}
