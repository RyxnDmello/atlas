from pydantic import BaseModel, ConfigDict


class ProjectQuery(BaseModel):
    """Reject query selectors on every Project operation."""

    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)
