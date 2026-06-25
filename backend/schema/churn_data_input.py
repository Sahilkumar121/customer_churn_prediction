from pydantic import BaseModel, Field
from typing import Annotated


class ChurnInput(BaseModel):
    gender: Annotated[str, Field(..., description="Either Male Or Female")]

    seniorCitizen: Annotated[int, Field(..., description="Either 0 or 1")]

    partner: Annotated[str, Field(..., description="Either Yes or No")]

    dependents: Annotated[str, Field(..., description="Either Yes or No")]

    tenure: Annotated[int, Field(..., ge=0, description="for how many months")]

    phoneService: Annotated[str, Field(..., description="Either Yes or No")]

    multipleLines: Annotated[
        str,
        Field(
            ...,
            description="Is there other services are ?",
            examples=["No phone service", "No", "Yes"],
        ),
    ]

    internetService: Annotated[
        str,
        Field(
            ...,
            description="Is there any internet ?",
            examples=["DSL", "Fiber Optic", "No"],
        ),
    ]

    onlineSecurity: Annotated[
        str,
        Field(
            ...,
            description="Is security online ?",
            examples=["No phone service", "No", "Yes"],
        ),
    ]

    onlineBackup: Annotated[
        str,
        Field(
            ...,
            description="Is there online backup ?",
            examples=["Yes", "No", "No internet Service"],
        ),
    ]

    deviceProtection: Annotated[
        str,
        Field(
            ...,
            description="Is device Protected ?",
            examples=["Yes", "No", "No internet Service"],
        ),
    ]

    techSupport: Annotated[
        str,
        Field(
            ...,
            description="Is tech support available ?",
            examples=["Yes", "No", "No internet Service"],
        ),
    ]

    streamingTv: Annotated[
        str,
        Field(
            ...,
            description="Is there streaming tv available ?",
            examples=["Yes", "No", "No internet Service"],
        ),
    ]

    streamingMovies: Annotated[
        str,
        Field(
            ...,
            description="Is there streaming movies available ?",
            examples=["Yes", "No", "No internet Service"],
        ),
    ]

    contract: Annotated[
        str,
        Field(
            ...,
            description="for how long the contract iss availabel",
            examples=["Month-to-month", "One year", "Two year"],
        ),
    ]

    paperlessBilling: Annotated[str, Field(..., description="Either Yes or No")]

    paymentMethod: Annotated[
        str,
        Field(
            ...,
            description="how was the payment done ?",
            examples=[
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card",
            ],
        ),
    ]

    monthlyCharges: Annotated[float, Field(..., ge=0, description="monthly amount")]

    totalCharges: Annotated[
        float, Field(..., description="total ammount spend by customer")
    ]
