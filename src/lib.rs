use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::types::PyDict;

const MAX_ITEMS: i64 = 100_000;

/// Return {i: i * i for i in range(n)} for 0 <= n <= 100_000.
#[pyfunction]
fn squares(py: Python<'_>, n: i64) -> PyResult<Bound<'_, PyDict>> {
    if !(0..=MAX_ITEMS).contains(&n) {
        return Err(PyValueError::new_err("n must be between 0 and 100000"));
    }
    let result = PyDict::new(py);
    for i in 0..n {
        result.set_item(i, i * i)?;
    }
    Ok(result)
}

#[pymodule]
fn rust_dictcomp(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(squares, module)?)
}
