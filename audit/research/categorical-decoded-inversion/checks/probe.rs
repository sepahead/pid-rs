// Export the actual fixed-width predicates inside this test build only.
pub(crate) fn order(r: &[[u8; 3]]) -> Vec<usize> {
    super::discrete_topo_order_3(r)
}

pub(crate) fn below(a: [u8; 3], b: [u8; 3]) -> bool {
    super::discrete_leq_3(a, b)
}
