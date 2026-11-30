use pyo3::exceptions::{PyTypeError, PyValueError};
use pyo3::prelude::*;
use pyo3::types::PyList;

const MAX_ITEMS: usize = 1_000_000;

/// Apply transform to each input that passes the optional predicate.
#[pyfunction]
#[pyo3(signature = (iterable, transform, predicate=None))]
fn list_comprehension<'py>(
    py: Python<'py>,
    iterable: &Bound<'py, PyAny>,
    transform: &Bound<'py, PyAny>,
    predicate: Option<&Bound<'py, PyAny>>,
) -> PyResult<Bound<'py, PyList>> {
    if !transform.is_callable() || predicate.is_some_and(|p| !p.is_callable()) {
        return Err(PyTypeError::new_err("transform and any supplied predicate must be callable"));
    }
    let output = PyList::empty(py);
    for (index, item) in iterable.try_iter()?.enumerate() {
        let item = item?;
        if index >= MAX_ITEMS {
            return Err(PyValueError::new_err("input exceeds 1,000,000 items"));
        }
        if let Some(test) = predicate {
            if !test.call1((&item,))?.is_truthy()? {
                continue;
            }
        }
        output.append(transform.call1((item,))?)?;
    }
    Ok(output)
}

#[pymodule]
fn rust_comprehension(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(list_comprehension, module)?)
}
